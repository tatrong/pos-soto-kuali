# POS Soto Kuali

A mobile-first web application and Progressive Web App (PWA) built for Soto Kuali to handle daily sales transactions, menu management, and daily revenue tracking.

## Key Features

* **Mobile-first cashier screen:** Built with touch-friendly controls, category filtering, quick cash presets, and automatic change calculation.
* **Daily receipt tracking:** Generates sequential daily invoice numbers (`SK-YYYYMMDD-XXX`) and stores item price snapshots so past receipts stay accurate even when menu prices change.
* **Daily sales summary:** Shows total revenue for the day, transaction count, top-selling items, and recent receipts.
* **Menu management:** Lets staff add new items, update prices, and toggle availability between available and out of stock.
* **PWA support:** Includes a web app manifest and service worker so it can be added to a phone home screen and cache basic assets.

## Interface Previews

| Cashier Screen (Mobile) | Receipt Modal (Mobile) |
| :---: | :---: |
| ![Cashier Screen](docs/screenshots/01-kasir-mobile.png) | ![Receipt Modal](docs/screenshots/02-nota-mobile.png) |

| Daily Report | Menu Management |
| :---: | :---: |
| ![Daily Report](docs/screenshots/03-laporan-harian.png) | ![Menu Management](docs/screenshots/04-kelola-menu.png) |

## Stack

* **Backend:** Python, Flask (Application Factory and Blueprints)
* **Database and ORM:** PostgreSQL or SQLite, Flask-SQLAlchemy, Flask-Migrate
* **Frontend:** HTML, Tailwind CSS, JavaScript
* **PWA and Security:** Web App Manifest, Service Worker, Flask-WTF (CSRF protection)
* **Production Server:** Gunicorn

## Project Structure

```text
pos-soto-kuali/
├── app/
│   ├── models/          # Category, Menu, Transaction, TransactionDetail
│   ├── routes/          # pos.py and admin.py blueprints
│   ├── static/          # manifest.json, sw.js, icon.svg
│   ├── templates/       # HTML templates with Tailwind CSS
│   ├── __init__.py      # create_app() factory
│   ├── config.py        # App and database configuration
│   └── extensions.py    # SQLAlchemy, Migrate, and CSRF instances
├── docs/
│   └── screenshots/     # Preview images for this README
├── .env.example         # Sample environment variables
├── .gitignore
├── Procfile             # Gunicorn process definition
├── requirements.txt
├── run.py
└── seed.py              # Initial categories and menu items