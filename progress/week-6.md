# Week 6 – System Design & Application Scaling

This week focused on understanding large-scale backend architecture and how applications grow beyond simple CRUD APIs.

---

## 📚 Topics Covered
- Monolithic vs Microservices Architecture
- Load Balancers (Nginx / HAProxy)
- Horizontal vs Vertical Scaling
- Stateless service architecture
- CDN, Reverse Proxy, Sharding, Replication

---

## 🧠 Key Concepts

| Concept | Meaning |
|---|---|
| Monolith | Entire backend in one codebase |
| Microservices | System split into independent services |
| Horizontal Scaling | Add more servers |
| Vertical Scaling | Add more power to one server |
| CDN | Delivers static files faster globally |

---

## System Design Diagram

Client → CDN → Load Balancer → App Servers → Database → Cache (Redis)


---

## Main Takeaways
✔ Scaling is about *speed + reliability*  
✔ Microservices reduce tight coupling  
✔ Load balancing prevents server overload  

---

## Next > Week-7
- Dockerization
- Container orchestration
