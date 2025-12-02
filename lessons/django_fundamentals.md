# 🌐 Django Fundamentals — Complete Lesson Guide

Django is a high-level Python web framework used to build powerful backend applications quickly, securely, and at scale.

---

## 📌 1. What is Django?

Django allows developers to build backend applications **without handling everything manually** by providing:

- Authentication system
- ORM (Database mapping)
- Admin panel
- URL routing
- Middleware
- Built-in security features

It follows the **MVT Architecture**.

---

## 📂 2. MVT Architecture (Model–View–Template)

| Layer | Role |
|---|---|
| **Model** | Represents database structure (tables, fields) |
| **View** | Handles request logic & interacts with model |
| **Template** | Renders output (HTML/JSON for APIs) |

---

## 🔧 3. Creating a Django Project

```bash
pip install django
django-admin startproject nexus
cd nexus
python manage.py runserver
