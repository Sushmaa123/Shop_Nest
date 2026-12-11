# ShopNest Django E-commerce

Includes signup/signin/signout, editable profile and password change, session shopping cart, authenticated wishlist, checkout, Razorpay Standard Checkout (test/live keys via environment), order history/details, stock decrement after verified payment, and staff dashboard plus Django admin.

## Windows setup
1. Extract ZIP and open the `ShopNest` folder containing `manage.py`.
2. Create and activate a virtual environment:
   ```bat
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install:
   ```bat
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and set Razorpay TEST key values. Do not commit `.env`.
5. Load environment variables in your terminal before starting Django. Easiest Windows CMD example:
   ```bat
   set RAZORPAY_KEY_ID=rzp_test_your_key_id
   set RAZORPAY_KEY_SECRET=your_test_key_secret
   set DJANGO_SECRET_KEY=replace-this-with-a-long-random-secret
   ```
   Or use `python-dotenv` by adding `from dotenv import load_dotenv; load_dotenv(BASE_DIR / ".env")` immediately after `BASE_DIR` in `shop_project/settings.py`.
6. Run migrations and seed catalogue:
   ```bat
   python manage.py migrate
   python manage.py seed_products
   python manage.py createsuperuser
   python manage.py runserver
   ```
7. Visit http://127.0.0.1:8000/ and /admin/.

## Razorpay test mode
Create API test keys in the Razorpay Dashboard. Configure `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` in the environment. The server creates an INR order using the Orders API and verifies the returned payment signature before marking the order paid and reducing stock. Use Razorpay's test checkout methods; no real funds should be used in test mode. Switch to live keys only after HTTPS, production settings, webhook/payment-status reconciliation, refund workflows, and deployment security are configured.

## Feature routes
- `/signup/`, `/signin/`, `/signout/`, `/profile/`
- `/cart/`, `/wishlist/`
- `/checkout/`
- `/orders/`
- `/staff/dashboard/` (staff only)
- `/admin/` (Django admin)

## Important production notes
This is a local development build, not yet production hardened. Set `DEBUG=False`, a strong secret, HTTPS, secure cookies, production database, static/media hosting, backups, logging, and monitoring before public launch. Add webhook reconciliation and a real refund workflow before processing live payments. Admin order status is managed in Django Admin. The custom dashboard is a summary; detailed product/category/order management is in Django Admin.


## Mock payment (no Razorpay account required)

ShopNest currently uses a local mock payment screen for development. It lets you simulate successful, failed, and cancelled payments. It does not contact a payment provider, collect payment credentials, or move real money. A successful simulated payment marks the order as paid and reduces product stock. A failed or cancelled simulation does not reduce stock.

No Razorpay account, PAN, API key, or payment SDK is required for this mock flow. Do not use mock payments to collect real customer payments.
