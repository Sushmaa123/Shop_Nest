# ShopNest Django E-commerce

ShopNest is a Django-based e-commerce application for local development and learning. It includes:

- Customer signup, sign-in and sign-out
- Editable customer profile and password change
- Session-based shopping cart
- Authenticated wishlist
- Product catalogue with categories and product detail pages
- Checkout with delivery information
- Local mock payment flow (successful, failed and cancelled payment simulations)
- Order history and order details
- Stock reduction only after a successful simulated payment
- Staff dashboard and Django admin for catalogue and order management

> **Payment note:** This version uses a local mock payment flow. It does not integrate with Razorpay or any other payment provider, does not collect card/bank credentials, and does not transfer real money. No Razorpay account, PAN, API keys or payment SDK are required.

## Requirements

- Windows 10/11
- Python 3.10 or newer
- Internet connection for installing Python packages

## Windows setup (Command Prompt)

### 1. Extract the project

Extract the ZIP file. Open Command Prompt and change directory to the `ShopNest` folder containing `manage.py`.

Example (adjust the path if you extracted the ZIP elsewhere):

```cmd
cd /d "%USERPROFILE%\Downloads\ShopNest_Django_Ecommerce_Mock_Payment\ShopNest"
```

Check that `manage.py`, `requirements.txt` and `db.sqlite3` are present:

```cmd
dir
```

### 2. Create and activate a virtual environment

```cmd
python -m venv venv
venv\Scripts\activate
```

When activated, `(venv)` should appear at the beginning of the command prompt.

### 3. Install dependencies

```cmd
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Apply database migrations

```cmd
python manage.py migrate
```

The ZIP includes an SQLite database with the existing catalogue and user data. Keep `db.sqlite3` in the project folder if you want to retain that data. Do not run `flush` or delete the database unless you intentionally want to remove its contents.

### 5. (Optional) Seed or refresh the product catalogue

The project includes a `seed_products` management command. Run it only if you want to create or refresh the sample catalogue:

```cmd
python manage.py seed_products
```

### 6. (Optional) Create a Django admin account

If you do not already have a staff/superuser account, create one:

```cmd
python manage.py createsuperuser
```

Follow the prompts to enter a username, email address and password.

### 7. Check the project and start the server

```cmd
python manage.py check
python manage.py runserver
```

Open the application in your browser:

- ShopNest: http://127.0.0.1:8000/
- Django admin: http://127.0.0.1:8000/admin/

Keep the Command Prompt window open while using the application. Press `Ctrl+C` in that window to stop the development server.

## Starting ShopNest next time

After the first-time setup, open Command Prompt and run:

```cmd
cd /d "%USERPROFILE%\Downloads\ShopNest_Django_Ecommerce_Mock_Payment\ShopNest"
venv\Scripts\activate
python manage.py runserver
```

If you extracted the project to a different location, update the `cd` path accordingly.

## Mock payment workflow

1. Register for a customer account or sign in.
2. Browse the catalogue and add one or more products to the cart.
3. Open the cart and continue to checkout.
4. Enter the delivery details and submit the checkout form.
5. On the mock payment screen, choose one of the available outcomes:
   - **Successful payment:** the order is marked as paid and product stock is reduced.
   - **Failed payment:** the payment is marked as failed and stock is unchanged.
   - **Cancel payment:** the payment remains pending and stock is unchanged.
6. Open order history to review the order and its payment status.

These outcomes are simulations for development and demonstration only. They must not be used to accept payments from real customers.

## Feature routes

- `/` — Home and product catalogue
- `/signup/` — Customer registration
- `/signin/` — Customer sign-in
- `/signout/` — Customer sign-out
- `/profile/` — Edit profile
- `/accounts/password_change/` — Change password (requires sign-in)
- `/cart/` — Shopping cart
- `/wishlist/` — Wishlist (requires sign-in)
- `/checkout/` — Checkout (requires sign-in)
- `/payment/mock/<order_id>/` — Mock payment screen
- `/orders/` — Order history (requires sign-in)
- `/orders/<order_id>/` — Order details (requires sign-in)
- `/staff/dashboard/` — Staff dashboard (staff only)
- `/admin/` — Django admin

## Important development and production notes

This project is configured for local development and is not production-hardened. Before any public deployment, review and configure at least the following:

- Set `DEBUG=False` and use a long, unique `DJANGO_SECRET_KEY` supplied securely through environment variables.
- Configure `DJANGO_ALLOWED_HOSTS` for the deployed domain.
- Use HTTPS and secure cookie settings.
- Use an appropriate production database instead of the included SQLite development database.
- Configure static and media file hosting, backups, logging and monitoring.
- Review authentication, authorization, input validation, rate limiting and error handling.
- Implement a real payment provider integration, server-side payment verification, webhook/payment-status reconciliation and a proper refund workflow before accepting live payments.

The mock payment screen is not a payment gateway and provides no real payment security or settlement. The custom staff dashboard is a summary; detailed product, category and order management is available through Django admin.
