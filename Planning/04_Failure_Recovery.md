# Failure & Recovery Plan

## Expected failures + handling
- Invalid login: show error, do not reveal which credential failed
- Permission denied: return 403 page or redirect with message
- Product out of stock during checkout:
  - show message, do not create order
- Email sending failure:
  - order still completes, but show message: "Order created, invoice email failed"
  - allow user to view invoice in app (optional future enhancement)
- Database connection issues:
  - show generic error, log full error server-side
- Token misuse (password reset):
  - if token invalid/expired: show “Link expired, request new reset”

## Recovery
- Cart remains in session until successful checkout
- Stock is reduced only after validation passes
- Use database transaction on checkout to avoid partial updates
