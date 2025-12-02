# Week 4 Progress — Celery, RabbitMQ & Task Queues

This week focused on scaling backend performance using asynchronous processing.
I learned how background workers are used in real applications to run long operations
without blocking requests or slowing down users.

---

## 🧠 Key Concepts Covered

| Topic | Summary |
|---|---|
| Celery | Distributed task queue for async execution |
| RabbitMQ | Message broker used to transfer job instructions |
| Redis | Alternative broker + caching engine |
| Workers | Background processes executing tasks |
| Scheduling | Run tasks periodically / cron-based execution |

---

## 🚀 Why Async Processing?

| Problem | Sync API | Async with Celery |
|---|---|---|
| Sending emails | Slow response | Background task ✔ |
| Processing large files | Freezes server | Runs outside request ✔ |
| Notification broadcasts | Heavy load | Queue distributes job ✔ |

Async systems make apps **scalable, responsive and production-ready.**

---

## 🔥 Practical Work Done

| Task | Status |
|---|---|
| Installed Celery in Django Project | ✔ |
| Configured RabbitMQ message broker | ✔ |
| Created async task functions | ✔ |
| Tested worker execution with delays | ✔ |
| Set periodic scheduled jobs | ✔ |

---

## 📌 Installation

```bash
pip install celery
sudo apt install rabbitmq-server  # Linux/Mac
rabbitmq-server start
