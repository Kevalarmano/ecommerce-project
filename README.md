# Django eCommerce App (Vendors & Buyers)

## Features
- Role-based users: Vendor / Buyer
- Vendors manage stores and products
- Buyers browse products, add to cart (session), checkout
- Checkout creates order, reduces stock, clears cart, sends invoice email
- Reviews: verified if purchased, unverified otherwise
- Password reset with expiring token link
- MariaDB database

## Setup (local)
### 1. Create virtual environment
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

### 2. Install dependencies
pip install -r requirements.txt

### 3. Configure environment
Create a .env file in the project root:
DJANGO_SECRET_KEY=change-me
DB_NAME=ecommerce_db
DB_USER=ecommerce_user
DB_PASSWORD=strongpassword
DB_HOST=127.0.0.1
DB_PORT=3306
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

### 4. Database
Create MariaDB database and user (see Planning docs).

### 5. Migrations
python manage.py makemigrations
python manage.py migrate

### 6. Create admin user
python manage.py createsuperuser

### 7. Run
python manage.py runserver

Visit:
- http://127.0.0.1:8000/
- /admin/ for admin panel
