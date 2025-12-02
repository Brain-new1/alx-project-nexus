# 🐳 Docker Introduction — Backend Engineering Lesson

Docker is a containerization technology that packages apps into **lightweight, portable containers** that run anywhere — same behavior in development, staging, and production.

---

## 🔥 Why Docker?

| Without Docker | With Docker |
|---|---|
| Different setup across machines | Same environment everywhere |
| Manual dependency installation | Auto-installed inside container |
| Deployment issues ("works on my machine") | Zero configuration conflict |
| Hard to scale | Build once → run anywhere |

**Docker solves environment problems.**

---

## 🧱 Key Concepts

| Term | Meaning |
|---|---|
| Image | Blueprint of an environment |
| Container | Running instance of an image |
| Dockerfile | Script used to build images |
| Volume | Stores persistent container data |
| Registry | Storage for images (DockerHub, AWS ECR) |

---

## 📌 Install Docker

Windows / Mac → Download from official Docker  

👉 https://www.docker.com/products/docker-desktop/

Check installation:

```bash
docker --version
