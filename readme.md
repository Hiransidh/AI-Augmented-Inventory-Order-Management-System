# Inventory & Order Management System with AI Forecasting

A production-style backend system built using Django REST Framework that manages inventory, orders, and integrates AI-based demand forecasting and reorder recommendations.

---

## 🚀 Features

### Authentication & Security
- Custom User model
- JWT-based authentication
- Role-Based Access Control (Admin, Manager, Customer)

### Inventory Management
- Product & inventory separation
- SKU-level uniqueness
- Reorder level configuration
- Real-time stock updates

### Order Management
- Customer order creation
- Order lifecycle (PENDING, CONFIRMED, CANCELLED)
- Automatic inventory deduction & restoration
- Role-based order visibility

### AI & Analytics
- SalesHistory event pipeline
- Demand forecasting using moving average
- Reorder recommendation based on forecast + safety buffer
- Analytics APIs for AI consumption

---

## 🏗 Architecture

- Modular Monolith Architecture
- Django REST Framework
- PostgreSQL / SQLite
- Clear separation of:
  - Auth
  - Business logic
  - AI services



---

## 🔐 Roles & Permissions

| Role     | Capabilities |
|--------|--------------|
| Admin  | Full access |
| Manager | Inventory, orders, AI analytics |
| Customer | Place & view own orders |

---

## 📡 Key APIs

### Authentication
- `POST /api/accounts/register/`
- `POST /api/accounts/login/`

### Inventory
- `GET /api/inventory/products/`
- `POST /api/inventory/products/` (Admin/Manager)

### Orders
- `POST /api/orders/create/`
- `POST /api/orders/{id}/status/`
- `GET /api/orders/my/`

### AI
- `GET /api/ai/sales-history/`
- `GET /api/ai/forecast/{product_id}/`
- `GET /api/ai/reorder/{product_id}/`

---  

## Order → SalesHistory → Forecast → Reorder Recommendation  

---  

## 🧠 AI Logic (Simple & Practical)

- Moving Average Demand Forecast
- Clean business-event driven data
- No black-box models

---

## 🛠 Tech Stack

- Python, Django, Django REST Framework
- JWT Authentication
- SQLite / PostgreSQL
- django-filter

---

## 📌 Why this project?

Designed to simulate **real enterprise backend systems** with:
- Correct business workflows
- Data-driven AI integration
- Clean, explainable architecture
