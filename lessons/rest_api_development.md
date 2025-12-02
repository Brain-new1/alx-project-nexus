# 🔥 REST API Development — Django REST Framework

REST (Representational State Transfer) is the most widely used style for building backend APIs.  
In this lesson, we focus on building REST APIs using **Django REST Framework (DRF)**.

---

## 1️⃣ What is a REST API?

A REST API allows clients (web, mobile, other services) to:

- Send **HTTP requests** (GET, POST, PUT, DELETE…)
- Receive **JSON responses**
- Interact with **resources** like `/items/`, `/users/`, `/orders/`

---

## 2️⃣ Core HTTP Methods

| Method | Purpose |
|---|---|
| GET | Read / List data |
| POST | Create new data |
| PUT/PATCH | Update existing data |
| DELETE | Remove data |

Example:

- `GET /items/` → list items  
- `POST /items/` → create new item  
- `GET /items/1/` → get item with id=1  
- `PUT /items/1/` → update item 1  
- `DELETE /items/1/` → delete item 1  

---

## 3️⃣ Install Django REST Framework

In your virtual environment:

```bash
pip install djangorestframework
