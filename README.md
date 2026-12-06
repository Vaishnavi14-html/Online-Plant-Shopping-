# Verdora — Online Plant Shopping & Nature Awareness

![Verdora](https://img.shields.io/badge/Verdora-Plant%20Shopping-2d6a4f?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-3.0-green?style=flat-square)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?style=flat-square)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square)

Verdora is an academic online plant-shopping and nature-awareness web application. It brings together a plant and gardening-products catalogue, account management, shopping cart and order workflows, and environmental event information.

> **Project status:** Learning/demo project. The repository includes a Flask backend, Jinja templates, static frontend assets, and a MySQL schema. A full end-to-end deployment and payment-provider integration have not been independently verified.

## Features

- User registration, login, logout, and profile-related functionality
- Password hashing using Werkzeug
- Plant and gardening-product catalogue
- Plant/product details, search, and category filtering
- Shopping cart management
- Checkout and order/order-item records
- Order confirmation workflow
- Environmental events and event registration
- Contact form
- Responsive pages using Bootstrap and custom CSS

## Technology stack

| Layer | Technologies |
|---|---|
| Frontend | HTML5, CSS3, JavaScript (ES6+), Bootstrap 5.3, Jinja templates |
| Backend | Python 3.8+, Flask 3.0 |
| Database | MySQL 8.0 |
| Database driver | PyMySQL (installed as a MySQLdb-compatible driver) |
| Security utilities | Werkzeug password hashing |

## Repository structure

The original application is inside the `Verdora/` directory. It is kept there to preserve the existing project layout and relative paths.

```text
Online-Plant-Shopping-/
├── README.md                 # Project overview (this page)
└── Verdora/
    ├── README.md             # Original detailed project README
    ├── QUICKSTART.md         # Short setup guide
    ├── SETUP_GUIDE.md        # Detailed setup notes
    ├── FEATURES.md           # Feature notes
    ├── backend/
    │   ├── app.py            # Flask routes and application setup
    │   ├── database_schema.sql
    │   └── requirements.txt
    └── frontend/
        ├── templates/        # Jinja HTML templates
        └── static/
            ├── css/
            └── js/
```

For the original detailed documentation, see [Verdora/README.md](Verdora/README.md). Additional notes: [Quick Start](Verdora/QUICKSTART.md), [Setup Guide](Verdora/SETUP_GUIDE.md), and [Features](Verdora/FEATURES.md).

## Prerequisites

- Python 3.8 or later
- MySQL Server 8.0 or later
- pip
- A code editor such as VS Code

## Setup and run locally

Run the commands from the repository root unless otherwise noted.

### 1. Clone the repository

```bash
git clone https://github.com/Vaishnavi14-html/Online-Plant-Shopping-.git
cd Online-Plant-Shopping-
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
cd Verdora/backend
pip install -r requirements.txt
```

### 4. Create the database

Start MySQL, then run the schema file from the repository root:

```bash
mysql -u root -p < Verdora/backend/database_schema.sql
```

The script creates the `verdora_db` database and its tables, and inserts sample categories, plants, products, and events.

### 5. Configure the local database and session settings

The current application configuration is defined in `Verdora/backend/app.py`. Before running locally, review the MySQL host, username, password, database name, and Flask session secret in that file and set values appropriate for your own machine.

Do not commit real passwords, production secret keys, or personal data. The repository currently contains development configuration values; replace them before use and move secrets to environment-based configuration before any public deployment.

### 6. Start Flask

From the `Verdora/backend` directory:

```bash
python app.py
```

Then open `http://127.0.0.1:5000` in your browser. Stop the development server with `Ctrl+C`.

## Database overview

The SQL schema defines tables for:

- `users` — account and profile data
- `categories` — plant and product categories
- `plants` and `products` — catalogue and inventory data
- `cart` — items added to a user's cart
- `orders` and `order_items` — order records and line items
- `payments` — payment method/status records
- `events` and `event_registrations` — environmental events and registrations
- `contact_messages` — submitted contact messages

## Payment and security notes

- The current order route writes a payment record and marks its status as completed after the order form is submitted. The inspected backend does not implement a verified Razorpay or PayPal gateway flow. Treat payment as a demonstration placeholder; do not enter real card, UPI, or banking details.
- Passwords are hashed using Werkzeug in the registration/login flow.
- The Flask secret key and MySQL credentials are currently configured directly in the application source. Replace these development values and externalize secrets before deployment.
- Review session cookie settings, CSRF protection, input validation, authorization, stock checks, and transaction handling before exposing the app publicly.
- This project has not been security-audited or load-tested.

## Known limitations and next improvements

- Add environment-based configuration for database credentials and Flask secret key.
- Add CSRF protection and production-safe session/cookie settings.
- Integrate a payment provider in sandbox mode with server-side payment verification, if required.
- Strengthen order processing with database transactions and stock-quantity validation.
- Add automated unit and integration tests for routes and database operations.
- Add an admin inventory-management interface and role-based access control.
- Add screenshots and a verified deployment guide after testing the app end to end.

## Author

**Vaishnavi Bramhankar**

Academic project: Online Plant Shopping System (Verdora).
