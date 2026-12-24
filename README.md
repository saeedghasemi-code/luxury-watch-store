# 🛍️ Luxury Watch Store API

A RESTful API for a luxury watch store built with **Django** and **Django REST Framework (DRF)**.

## 🚀 Technologies
- Django 6
- Django REST Framework (DRF)
- PostgreSQL
- Django Debug Toolbar
- drf-spectacular (Swagger)
- python-decouple

## ⚙️ Features
- Product list with brand and category (`select_related`)
- Product detail with images, colors, comments (`prefetch_related`)
- Luxury special products with average price (`aggregate`)
- Wishlist per user (`IsAuthenticated` + optimized queries)
- Auto-increment `click_count` using `F()` expression
- Custom User model with `phone_number`
- No N+1 queries verified with Django Debug Toolbar
- Swagger API documentation

## 📚 API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/products/` | List all products |
| GET | `/api/products/{slug}/` | Product detail |
| GET | `/api/luxury-special/` | Special luxury products |
| GET | `/api/me/wishlist/` | Current user's wishlist |
| GET | `/api/docs/` | Swagger documentation |

## 🛠️ How to Run
1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `source venv/Scripts/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create `.env` file (copy `.env.example` and set your DB credentials).
6. Run migrations: `python manage.py migrate`
7. Start the server: `python manage.py runserver`
