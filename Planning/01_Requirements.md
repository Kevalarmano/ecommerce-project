# System Requirements

## User roles
### Buyer
- Register and log in as a buyer
- Browse stores and products
- View product details and reviews
- Add products to cart (cart stored in session)
- Update cart quantities / remove items
- Checkout (creates order + order items, clears cart)
- Receive invoice email after checkout
- Leave reviews (verified if purchased, otherwise unverified)

### Vendor
- Register and log in as a vendor
- Create stores
- View / edit / delete own stores
- Add / edit / delete products in own stores
- View product list per store

## Core entities
- User (custom user model) with role: BUYER or VENDOR
- Store (belongs to a vendor)
- Product (belongs to a store)
- Order (belongs to buyer)
- OrderItem (order line items)
- Review (belongs to buyer + product; verified flag)

## System rules
- Vendor can only manage their own stores/products
- Buyer can add any product to cart
- Cart is stored in Django session
- Checkout must:
  - validate stock
  - reduce stock
  - create order and order items
  - clear cart
  - email invoice to buyer
- Review verification:
  - verified if buyer has an order item for that product
  - otherwise unverified

## Non-functional requirements
- Authentication required for vendor dashboard and checkout
- Secure password storage via Django auth
- CSRF protection enabled
- Use permissions and access checks per view
- Use relational DB (MariaDB recommended)
- Robust error handling and clear user messages
