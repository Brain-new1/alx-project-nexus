# Week 3 Progress Report

### 🏗 Main Topics Covered
- Database Relationships (One-to-One, One-to-Many, Many-to-Many)
- ForeignKeys & on_delete behaviors
- Django ORM deep practice
- Pagination & Filtering APIs using DRF
- Query Optimization (select_related / prefetch_related)

---

### 📌 What I Did Practically

| Task | Tools Used | Status |
|---|---|---|
| Created related models using ForeignKey | Django ORM | ✔ |
| Implemented Many-to-Many relations | Django Models | ✔ |
| Tested Database Joins | QuerySet API | ✔ |
| Added Pagination & Filters to API responses | DRF | ✔ |

---

### 🔥 Sample Code Work

#### Models with ForeignKey (One-to-Many)
```python
class Category(models.Model):
    name = models.CharField(max_length=100)

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
