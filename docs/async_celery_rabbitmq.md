# Asynchronous Tasks with Celery & RabbitMQ

This document explains how asynchronous processing works in a Django backend using **Celery** and **RabbitMQ**.

---

## 1. Why Asynchronous Processing?

Some operations are:

- Slow (sending emails, processing files)
- Not critical to complete during the HTTP request

If handled synchronously:

- Requests become very slow
- Server resources get blocked
- User experience suffers

Solution: use **background tasks** handled by **workers**.

---

## 2. Celery Overview

**Celery** is a distributed task queue.

- You define tasks as Python functions.
- Tasks are sent to a **broker** (e.g. RabbitMQ, Redis).
- Celery workers pull tasks from the broker and execute them.

Key parts:

- Producer → Django app sending tasks
- Broker → RabbitMQ or Redis
- Worker → Process executing tasks
- Result backend (optional) → Store task results

---

## 3. RabbitMQ Overview

**RabbitMQ** is a message broker:

- Receives messages from producers
- Stores them in queues
- Delivers messages to consumers (workers)

In our case, Celery uses it to manage task queues.

---

## 4. Installing Celery & RabbitMQ

Example install (dependencies):

```bash
pip install celery
pip install redis  # if using Redis as broker
# For RabbitMQ, install via system package manager
# Example (Ubuntu):
# sudo apt-get install rabbitmq-server
# sudo service rabbitmq-server start
