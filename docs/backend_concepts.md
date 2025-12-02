# Backend Engineering Concepts

This document summarizes the core backend concepts learned during the ProDev Backend Engineering program.

---

## 1. What Is a Backend?

The **backend** is the server-side part of an application. It is responsible for:

- Receiving and handling client requests (web, mobile, other services)
- Applying business logic
- Interacting with databases and third-party services
- Returning responses (often JSON for APIs)

Without a backend, an app cannot securely store data or apply complex logic.

---

## 2. Request–Response Lifecycle

Typical HTTP flow:

1. Client sends a request (GET, POST, PUT, DELETE…).
2. Web server / backend framework (e.g., Django) receives the request.
3. URL is matched to a specific **view** or controller.
4. View executes business logic:
   - Validation
   - Database operations
   - Calling services / external APIs
5. View returns a **Response** object (JSON, HTML, file, etc.).
6. Client receives the response and updates the UI.

In Django REST Framework (DRF), views usually respond with JSON for REST APIs.

---

## 3. MVT / MVC Architecture

Django uses the **MVT pattern** (Model–View–Template):

- **Model**  
  Python classes that map to database tables.
- **View**  
  Functions or classes that handle requests and return responses.
- **Template**  
  HTML (for websites). For APIs we use **serializers** instead of templates.

In DRF:

- Models → Database schema  
- Serializers → Convert model instances to/from JSON  
- ViewSets / APIViews → Handle API requests

---

## 4. RESTful APIs

**REST (Representational State Transfer)** is an architectural style for APIs.

Main characteristics:

- Resources represented by URLs, e.g.:
  - `/api/items/`
  - `/api/users/1/`
- HTTP methods:
  - `GET` → Read
  - `POST` → Create
  - `PUT/PATCH` → Update
  - `DELETE` → Delete
- Stateless:
  - Each request contains all necessary info (no server-side session state required).

Django REST Framework helps build RESTful APIs quickly with:

- Serializers
- Generic views / ViewSets
- Routers
- Authentication and permissions

---

## 5. Authentication & Authorization

- **Authentication** → Verify *who* the user is.
- **Authorization** → Check *what* the user is allowed to do.

Common methods:

- Session authentication (cookies)
- Token authentication (DRF tokens)
- **JWT (JSON Web Token)** for stateless auth in APIs
- Role-based access control (admin, staff, normal user, etc.)

---

## 6. Status Codes & Error Handling

Backend services must return correct HTTP status codes:

- `200 OK` – Successful request
- `201 Created` – New resource created
- `400 Bad Request` – Invalid client data
- `401 Unauthorized` – Authentication required/failed
- `403 Forbidden` – Not allowed to access
- `404 Not Found` – Resource not found
- `500 Internal Server Error` – Unexpected server failure

Good error handling:

- Validates input
- Returns clear error messages
- Avoids exposing sensitive internal details

---

## 7. Logging & Monitoring

Logging is essential in production:

- Logs help debug issues and track behavior.
- Monitor:
  - Errors
  - Slow requests
  - Important business events

Tools:
- Django logging configuration
- External systems like ELK stack, Sentry, or cloud monitoring.

---

## 8. Key Takeaways

- Backend = core logic + data layer of an application.
- RESTful APIs expose backend functionality to clients.
- Clean architecture, security, performance, and good error handling are critical to professional backend systems.
