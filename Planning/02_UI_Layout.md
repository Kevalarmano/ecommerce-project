# UI Layout Plan

## Navigation
- Home: product browsing
- Auth: register/login/logout
- Buyer: cart, checkout
- Vendor: dashboard, stores, products

## Pages
### Public
- Home page: list stores + featured/latest products
- Product detail page: images (optional), price, stock, reviews, add-to-cart

### Auth
- Register page: choose role (buyer/vendor)
- Login page

### Buyer
- Cart page: line items, quantities, totals, remove/update
- Checkout success page: order number and invoice sent confirmation
- Add review page: rating + comment

### Vendor
- Dashboard: quick links (stores/products)
- Store list page: list own stores + create new
- Store form: create/edit
- Product list page: list products for a store
- Product form: create/edit

## UX notes
- Keep actions obvious: “Add to cart”, “Checkout”, “Create store”, “Add product”
- Always show messages for success/failure
- Prevent vendors from seeing buyer-only pages and vice versa
