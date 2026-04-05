# 💰 Finance Dashboard Backend (Django)

## 📌 Overview

This project is a backend system for a finance dashboard that manages users, financial transactions, and analytics with role-based access control.

It is built using **Django** and **Django REST Framework (DRF)** and demonstrates clean API design, data modeling, and backend logic.

---

## 🚀 Features

### 👤 1. User & Role Management

* Custom user model
* Roles:

  * **Admin** → Full access
  * **Analyst** → View records + analytics
  * **Viewer** → Dashboard only
* User status (Active / Inactive)
* Admin-only user management APIs

---

### 💰 2. Financial Records Management

* Create, update, delete transactions
* Fields:

  * Amount
  * Type (Income / Expense)
  * Category
  * Date
  * Notes
* Filtering:

  * By type
  * By category
  * By date range
* Soft delete implemented

---

### 📊 3. Dashboard Summary APIs

* Total income
* Total expenses
* Net balance
* Category-wise totals
* Monthly trends
* Weekly trends
* Recent activity

---

### 🔐 4. Access Control (RBAC)

Role-based permissions implemented using DRF:

| Feature            | Viewer | Analyst | Admin |
| ------------------ | ------ | ------- | ----- |
| Dashboard          | ✅      | ✅       | ✅     |
| Transactions View  | ❌      | ✅       | ✅     |
| Create/Edit/Delete | ❌      | ❌       | ✅     |
| User Management    | ❌      | ❌       | ✅     |

---

### ⚠️ 5. Validation & Error Handling

* Amount must be positive
* Proper HTTP status codes
* Clear error messages
* Restricted access for unauthorized roles

---

### 🗄️ 6. Data Persistence

* SQLite (default)
* Can be upgraded to PostgreSQL

---

## 🔑 Authentication

* JWT Authentication using `SimpleJWT`

### Login API:

```bash
POST /api/login/
```

---

## 📡 API Endpoints

### 👤 Users

```bash
GET /api/users/
POST /api/users/
GET /api/users/{id}/
PUT /api/users/{id}/
DELETE /api/users/{id}/
```

---

### 💰 Transactions

```bash
GET /api/transactions/
POST /api/transactions/
PUT /api/transactions/{id}/
DELETE /api/transactions/{id}/
```

Filters:

```bash
/api/transactions/?type=INCOME
/api/transactions/?category=Food
/api/transactions/?start_date=2026-01-01&end_date=2026-01-31
```

---

### 📊 Dashboard

```bash
GET /api/dashboard/summary/
GET /api/dashboard/categories/
GET /api/dashboard/monthly/
GET /api/dashboard/weekly/
GET /api/dashboard/recent/
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/your-username/finance-dashboard-backend.git
cd finance-dashboard
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Run Migrations

```bash
python manage.py migrate
```

---

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

---

### 5. Run Server

```bash
python manage.py runserver
```

---

## 🧪 Testing APIs

Use:

* Postman (recommended)
* DRF browser UI
* cURL

---

## 🧠 Design Decisions

* Used **Django REST Framework** for structured API design
* Implemented **RBAC using custom permission classes**
* Used **Django ORM aggregation (Sum, annotate)** for analytics
* Implemented **soft delete** for data safety
* Separated apps for modular design:

  * users
  * transactions
  * dashboard

---

## ⭐ Optional Enhancements (Future Scope)

* Pagination (enabled)
* Search support
* Swagger API documentation
* Unit testing
* Rate limiting

---

## 👨‍💻 Author

Abhilash
B.Tech AIML Graduate
Backend Developer (Django)

---

## 📌 Notes

This project is built as part of a backend engineering assignment and focuses on clean architecture, maintainability, and logical design rather than production-scale complexity.
