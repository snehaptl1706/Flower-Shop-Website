# Flower Shop Website

A Flask and SQLite web application for an online flower shop, organized into separate `frontend` and `backend` directories.

## Project Structure

```text
flower_shop_flask/
├── backend/
│   ├── app.py              # Flask application and routes
│   ├── check_db.py         # Database inspection script
│   ├── database/
│   │   └── init_db.py      # Database initialization script
│   ├── flower.db           # SQLite database
│   └── requirements.txt    # Python dependencies
└── frontend/
    ├── static/
    │   ├── css/            # Stylesheets
    │   ├── images/         # Product and UI assets
    │   └── js/             # Client-side scripts
    └── templates/          # Jinja2 HTML templates
        ├── index.html
        ├── cart.html
        ├── checkout.html
        ├── favorites.html
        ├── payment_form.html
        ├── payment_success.html
        └── profile.html
```

## Features

- **Product Catalog (`/`)**: Displays available flower products from the SQLite `products` table.
- **Shopping Cart (`/cart`, `/add_to_cart/<id>`, `/remove/<id>`)**: Add/remove items and view total price.
- **Checkout & Payment (`/checkout`, `/payment`)**: Select a payment method (Credit / Debit Card, UPI, Net Banking, Wallet) and complete checkout.
- **Favorites (`/favorites`, `/add_to_favorites/<id>`, `/remove_favorite/<id>`)**: Save and manage favorite products.
- **User Profile (`/profile`, `/update_profile`)**: View and update user contact and shipping details.
- **Contact Form (`/contact`)**: Submit customer inquiries stored in the `contact` table.

## Setup & Running

1. Install Flask (if not already installed):
   ```bash
   pip install flask
   ```

2. Note on separated folders:
   `backend/app.py` currently uses `Flask(__name__)` with default `templates/` and `static/` paths. To run it directly with the separated `frontend/` folder, either configure `template_folder="../frontend/templates"` and `static_folder="../frontend/static"` in `backend/app.py`, or run from a structure where `templates/` and `static/` are accessible to Flask.

3. Run the application:
   ```bash
   cd backend
   python app.py
   ```
   The server starts at `http://127.0.0.1:5000`.
