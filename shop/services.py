from decimal import Decimal
from django.db import transaction
from django.core.mail import send_mail
from django.conf import settings
from .models import Product, Order, OrderItem

CART_SESSION_KEY = "cart"


def get_cart(session):
    return session.get(CART_SESSION_KEY, {})


def save_cart(session, cart):
    session[CART_SESSION_KEY] = cart
    session.modified = True


def cart_totals(cart):
    total = Decimal("0.00")
    items = []
    for product_id, qty in cart.items():
        product = Product.objects.select_related("store").get(id=product_id)
        line = product.price * qty
        total += line
        items.append((product, qty, line))
    return items, total


def build_invoice_text(order: Order) -> str:
    lines = [f"Invoice for Order #{order.id}", ""]
    for item in order.items.select_related("product", "product__store").all():
        lines.append(
            f"- {item.product.name} (Store: {item.product.store.name}) "
            f"x{item.quantity} @ {item.price_each} = {item.line_total()}"
        )
    lines.append("")
    lines.append(f"Total: {order.total}")
    return "\n".join(lines)


@transaction.atomic
def checkout(buyer, session):
    cart = get_cart(session)
    if not cart:
        raise ValueError("Cart is empty.")

    # Validate stock + lock rows
    product_ids = list(cart.keys())
    products = Product.objects.select_for_update().filter(id__in=product_ids)

    product_map = {str(p.id): p for p in products}
    for pid, qty in cart.items():
        p = product_map.get(str(pid))
        if p is None:
            raise ValueError("A product in your cart no longer exists.")
        if qty <= 0:
            raise ValueError("Invalid quantity in cart.")
        if p.stock < qty:
            raise ValueError(f"Not enough stock for {p.name}.")

    # Create order
    order = Order.objects.create(buyer=buyer, total=0)

    total = Decimal("0.00")
    for pid, qty in cart.items():
        p = product_map[str(pid)]
        OrderItem.objects.create(
            order=order, product=p, quantity=qty, price_each=p.price
        )
        p.stock -= qty
        p.save(update_fields=["stock"])
        total += p.price * qty

    order.total = total
    order.save(update_fields=["total"])

    # Clear cart
    save_cart(session, {})

    # Email invoice (console backend by default)
    invoice = build_invoice_text(order)
    try:
        send_mail(
            subject=f"Your invoice - Order #{order.id}",
            message=invoice,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[buyer.email] if buyer.email else [],
            fail_silently=False,
        )
    except Exception:
        # Order is still valid; caller can show a warning message
        return order, False

    return order, True
