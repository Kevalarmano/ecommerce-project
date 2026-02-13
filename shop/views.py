from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.conf import settings

from .models import Store, Product, Review, User, OrderItem
from .forms import RegisterForm, StoreForm, ProductForm, ReviewForm
from .permissions import vendor_required, buyer_required
from .services import get_cart, save_cart, cart_totals, checkout
from .tokens import password_reset_token


def home(request):
    stores = Store.objects.all().select_related("vendor")
    products = Product.objects.all().select_related("store").order_by("-id")[:12]
    return render(request, "home.html", {"stores": stores, "products": products})


def product_detail(request, product_id):
    product = get_object_or_404(Product.objects.select_related("store"), id=product_id)
    reviews = product.reviews.select_related("buyer").order_by("-created_at")
    return render(
        request, "buyer/product_detail.html", {"product": product, "reviews": reviews}
    )


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = form.cleaned_data["role"]
            user.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "auth/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is None:
            messages.error(request, "Invalid credentials.")
        else:
            login(request, user)
            return redirect("home")
    return render(request, "auth/login.html")


@login_required
def logout_view(request):
    logout(request)
    return redirect("home")


# ---------------- Vendor ----------------


@login_required
@vendor_required
def vendor_dashboard(request):
    return render(request, "vendor/dashboard.html")


@login_required
@vendor_required
def store_list(request):
    stores = Store.objects.filter(vendor=request.user)
    return render(request, "vendor/store_list.html", {"stores": stores})


@login_required
@vendor_required
def store_create(request):
    if request.method == "POST":
        form = StoreForm(request.POST)
        if form.is_valid():
            store = form.save(commit=False)
            store.vendor = request.user
            store.save()
            return redirect("store_list")
    else:
        form = StoreForm()
    return render(request, "vendor/store_form.html", {"form": form, "mode": "Create"})


@login_required
@vendor_required
def store_edit(request, store_id):
    store = get_object_or_404(Store, id=store_id, vendor=request.user)
    if request.method == "POST":
        form = StoreForm(request.POST, instance=store)
        if form.is_valid():
            form.save()
            return redirect("store_list")
    else:
        form = StoreForm(instance=store)
    return render(request, "vendor/store_form.html", {"form": form, "mode": "Edit"})


@login_required
@vendor_required
def store_delete(request, store_id):
    store = get_object_or_404(Store, id=store_id, vendor=request.user)
    if request.method == "POST":
        store.delete()
        return redirect("store_list")
    return render(
        request, "vendor/store_form.html", {"delete_confirm": True, "store": store}
    )


@login_required
@vendor_required
def product_list(request, store_id):
    store = get_object_or_404(Store, id=store_id, vendor=request.user)
    products = store.products.all()
    return render(
        request, "vendor/product_list.html", {"store": store, "products": products}
    )


@login_required
@vendor_required
def product_create(request, store_id):
    store = get_object_or_404(Store, id=store_id, vendor=request.user)
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.store = store
            product.save()
            return redirect("product_list", store_id=store.id)
    else:
        form = ProductForm()
    return render(
        request,
        "vendor/product_form.html",
        {"form": form, "store": store, "mode": "Create"},
    )


@login_required
@vendor_required
def product_edit(request, store_id, product_id):
    store = get_object_or_404(Store, id=store_id, vendor=request.user)
    product = get_object_or_404(Product, id=product_id, store=store)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_list", store_id=store.id)
    else:
        form = ProductForm(instance=product)
    return render(
        request,
        "vendor/product_form.html",
        {"form": form, "store": store, "mode": "Edit"},
    )


@login_required
@vendor_required
def product_delete(request, store_id, product_id):
    store = get_object_or_404(Store, id=store_id, vendor=request.user)
    product = get_object_or_404(Product, id=product_id, store=store)
    if request.method == "POST":
        product.delete()
        return redirect("product_list", store_id=store.id)
    return render(
        request,
        "vendor/product_form.html",
        {"delete_confirm": True, "product": product, "store": store},
    )


# ---------------- Buyer + Cart ----------------


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = get_cart(request.session)
    pid = str(product.id)
    cart[pid] = cart.get(pid, 0) + 1
    save_cart(request.session, cart)
    return redirect("cart")


def cart_view(request):
    cart = get_cart(request.session)
    items = []
    total = 0
    if cart:
        items, total = cart_totals({int(k): v for k, v in cart.items()})
    return render(request, "buyer/cart.html", {"items": items, "total": total})


def update_cart(request):
    if request.method != "POST":
        return redirect("cart")
    cart = get_cart(request.session)
    for key, val in request.POST.items():
        if key.startswith("qty_"):
            pid = key.replace("qty_", "")
            try:
                qty = int(val)
            except ValueError:
                qty = 0
            if qty <= 0:
                cart.pop(pid, None)
            else:
                cart[pid] = qty
    save_cart(request.session, cart)
    return redirect("cart")


@login_required
@buyer_required
def checkout_view(request):
    if request.method == "POST":
        try:
            order, emailed = checkout(request.user, request.session)
            if not emailed:
                messages.warning(
                    request, "Order created, but invoice email could not be sent."
                )
            return render(request, "buyer/checkout_success.html", {"order": order})
        except Exception as e:
            messages.error(request, str(e))
            return redirect("cart")
    return redirect("cart")


@login_required
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Determine verified purchase
    purchased = OrderItem.objects.filter(
        order__buyer=request.user, product=product
    ).exists()

    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.buyer = request.user
            review.verified = purchased
            review.save()
            return redirect("product_detail", product_id=product.id)
    else:
        form = ReviewForm()

    return render(
        request,
        "reviews/add_review.html",
        {"form": form, "product": product, "purchased": purchased},
    )


# ---------------- Password reset ----------------


def password_reset_request(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        user = User.objects.filter(email=email).first()
        if user:
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = password_reset_token.make_token(user)
            reset_url = request.build_absolute_uri(
                reverse("password_reset_confirm", args=[uid, token])
            )
            send_mail(
                subject="Password reset",
                message=f"Use this link to reset your password (it expires): {reset_url}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=True,
            )
        messages.info(request, "If that email exists, a reset link was sent.")
        return redirect("login")
    return render(request, "auth/password_reset_request.html")


def password_reset_confirm(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except Exception:
        user = None

    if user is None or not password_reset_token.check_token(user, token):
        messages.error(request, "Reset link is invalid or expired.")
        return redirect("password_reset_request")

    if request.method == "POST":
        new_password = request.POST.get("password1")
        confirm = request.POST.get("password2")
        if not new_password or new_password != confirm:
            messages.error(request, "Passwords do not match.")
        else:
            user.set_password(new_password)
            user.save()
            messages.success(request, "Password reset successful. You can log in now.")
            return redirect("login")

    return render(request, "auth/password_reset_confirm.html")
