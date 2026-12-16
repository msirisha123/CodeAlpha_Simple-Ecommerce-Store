# CodeAlpha Simple E-commerce Store

A beginner-friendly e-commerce project built with Django, SQLite, HTML, CSS and JavaScript.

## Features
- Product listing and search
- Product detail pages
- Session-based shopping cart (add, update, remove)
- User registration, login and logout
- Checkout and order creation
- Order history for logged-in users
- Django admin for managing products and orders

## Requirements
- Python 3.10+
- pip

## Run in VS Code / Windows

Open this folder in VS Code, then open Terminal:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_products
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/

On macOS/Linux, activate the environment with:
```bash
source venv/bin/activate
```

## GitHub upload

Create a public repository named `CodeAlpha_EcommerceStore`, then run:

```bash
git init
git add .
git commit -m "Build CodeAlpha e-commerce store"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/CodeAlpha_EcommerceStore.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Demo video / LinkedIn
Record a 2–4 minute screen recording showing:
1. Home page and product search
2. Product details and adding an item to cart
3. Registration/login
4. Checkout and order history
5. Django admin product management

Suggested LinkedIn caption:

> I completed my Simple E-commerce Store project as part of the CodeAlpha internship task. It is built with Django, Python, HTML, CSS, JavaScript and SQLite. Features include product listings, product details, shopping cart, user authentication and order processing.
>
> GitHub: [PASTE YOUR REPOSITORY LINK]
>
> #CodeAlpha #Django #Python #WebDevelopment #Internship

## Notes
- Checkout creates an order record; this demo does not process real payments.
- Product images are optional. Add image files through Django admin.
- This is an educational starter project. Before production use, add payment integration, shipping/tax rules, stronger deployment settings, HTTPS, email verification and security review.
