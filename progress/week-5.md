# Week 5 Progress — Redis Caching & WebSockets

This week was focused on making backend applications faster, scalable,
and capable of real-time communication — a major leap toward production-level software.

---

## 🚀 Topics Covered

| Main Topic | What I Learned |
|---|---|
| Redis Caching | Faster data retrieval, reduced DB load |
| Query Optimization | select_related, prefetch_related, indexing |
| WebSocket Communication | Real-time messaging + live updates |
| Channels in Django | WebSocket integration layer |
| Performance Architecture | How large apps reduce response time |

---

## ⚡ Why Caching Matters

| Situation | Without Cache | With Redis Cache |
|---|---|---|
| High DB reads | Slow | Fast |
| Repeated queries | Wasteful | Instant fetch |
| API scalability | Hard | Smooth |

Caching = **speed + scalability + cost efficiency**

---

## 🔥 Practical Work Done

| Task | Result |
|---|---|
| Installed Redis | ✔ |
| Implemented cache in Django views | ✔ |
| Configured WebSocket channels | ✔ |
| Created real-time message stream | ✔ |

---

## 📌 Redis Installation

```bash
sudo apt install redis
redis-server
