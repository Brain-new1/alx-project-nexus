# 🗄 Database Design – Backend Engineering Reference

Database design is the foundation of backend applications.  
Good schema design ensures efficient data storage, fast queries, low duplication, and high reliability.

This document summarizes key database principles, normalization, indexing, relationships, and Django implementation.

---

## 1️⃣ What is Database Design?

Database design is the process of organizing data into structured tables.

### A good database design should:
✔ Avoid duplication  
✔ Maintain data integrity  
✔ Be scalable and query-efficient  
✔ Represent relationships clearly  

---

## 2️⃣ Entities & Tables

A table represents an **entity**, such as:

| Entity | Attributes |
|---|---|
| User | id, name, email, password |
| Product | id, name, price, category |
| Order | id, user_id, status, total |

Each entity becomes a **model** in Django.

---

## 3️⃣ Relationships in Databases

### 🔸 One-to-One (1–1)
One record maps to exactly one other record

Example: User ↔ Profile  

```python
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()
