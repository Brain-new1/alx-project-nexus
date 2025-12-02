# Week 7 – Docker & Containerization

Week 7 was centered around application environment consistency using containers.

---

## 🔧 Skills Learned

| Tool | Usage |
|---|---|
| Docker | App packaging |
| Dockerfile | Build environment config |
| Docker Compose | Run multi-service systems |

---

## Example Dockerfile

```dockerfile
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
