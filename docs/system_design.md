# System Design Fundamentals

This document summarizes the main system design concepts learned in the program:  
how to build scalable, reliable, and maintainable backend systems.

---

## 1. Monolithic vs Microservices

### Monolithic Architecture

- Entire application (auth, users, orders, payments, etc.) in a **single codebase**.
- Deployed as one unit.
- Pros:
  - Easy to start
  - Simple deployment
- Cons:
  - Hard to scale parts independently
  - Large codebase can become hard to maintain

### Microservices Architecture

- Application split into **small, independent services**:
  - `auth-service`, `order-service`, `payment-service`, etc.
- Services communicate over HTTP/REST, gRPC, or message queues.
- Pros:
  - Independent deployments
  - Each service can scale individually
- Cons:
  - More complex operations
  - Requires strong DevOps / monitoring

---

## 2. Scaling: Vertical vs Horizontal

### Vertical Scaling

- Increase resources of a single server:
  - More CPU
  - More RAM
- Simple, but has limits and can be expensive.

### Horizontal Scaling

- Add more servers/instances and distribute traffic between them.
- Requires **load balancing**.

---

## 3. Load Balancers

A load balancer:

- Sits between clients and backend servers.
- Distributes requests across multiple instances.
- Detects unhealthy instances and removes them from rotation.

Common tools: Nginx, HAProxy, AWS ELB, Cloud provider load balancers.

---

## 4. Caching Layer

Caching improves performance and reduces load.

- Common cache: **Redis**
- Stores frequently used data in memory.
- Reduces repeated database reads.

Use cases:

- Frequently requested lists
- User profiles
- Dashboard data
- Pre-computed statistics

---

## 5. Databases in System Design

### Techniques

- **Replication**  
  - One primary DB for writes; one or multiple replicas for reads.
- **Sharding**  
  - Split data across multiple databases based on key (region, user ID, etc.).
- **Indexes**  
  - Speed up read queries for specific columns.

Design considerations:

- Data consistency
- Write/read balance
- Backup and disaster recovery

---

## 6. Asynchronous Processing

Some tasks should not block user requests:

- Sending emails
- Generating reports
- Processing large files
- Sending notifications

Use **task queues**:

- Celery workers
- Message broker: RabbitMQ or Redis

Benefits:

- Faster user responses
- Better user experience
- Systems can handle more load

---

## 7. High Availability & Fault Tolerance

To keep the system running even when parts fail:

- Multiple app instances behind a load balancer
- Database replication and automatic failover
- Health checks and auto-restart
- Deploy across multiple zones/regions where possible

---

## 8. Example High-Level Architecture

A typical backend architecture:

- Client (Web/Mobile)
- CDN (for static content)
- Load Balancer
- Multiple Backend Servers (Django/DRF)
- Redis Cache
- Primary + Replica Database
- Message Queue (RabbitMQ)
- Celery Workers for background tasks

---

## 9. Key Takeaways

- System design is about **scalability, reliability, and performance**.
- Use load balancing and horizontal scaling for high traffic.
- Use caching and async workers to reduce load on core services.
- Plan for failures: logs, monitoring, backups, and redundancy.
