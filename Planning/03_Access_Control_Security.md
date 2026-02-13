# Access Control & Security

## Authentication
- Use Django authentication
- Use a custom user model with a role field
- Enforce login with @login_required

## Authorisation
- Vendor-only views:
  - create/edit/delete stores
  - create/edit/delete products
  - vendor dashboard
- Buyer-only views:
  - checkout
  - add review (logged in required)
- Access checks:
  - vendor must own the store/product they modify

## Data security
- Use CSRF protection for forms
- Validate all user input in Django Forms
- Store secrets in environment variables (SECRET_KEY, DB password, email password)
- Use password reset tokens that expire
- Never store plain passwords

## Sessions
- Cart stored in session, not in database
- Validate cart contents server-side at checkout (price and stock)
