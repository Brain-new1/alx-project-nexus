# 🧠 GraphQL API — Backend Development Lesson

GraphQL is a modern API technology that allows clients to request **exact data** they need — nothing more, nothing less.  
Unlike REST where multiple endpoints may be required, GraphQL uses **a single endpoint** to fetch data.

---

## 🔥 Why GraphQL over REST?

| Feature | REST API | GraphQL |
|---|---|---|
| Data Fetching | Over-fetching/Under-fetching | Exact fields requested |
| Endpoints | Multiple | Single endpoint `/graphql` |
| Request Flexibility | Fixed response data | Client chooses fields |
| Real-time Support | Hard | Subscriptions supported |

GraphQL is ideal for dashboards, analytics, and mobile apps where **data optimization matters**.

---

## 1️⃣ Basic GraphQL Schema Example

```graphql
type Item {
  id: ID!
  name: String!
  price: Float!
}
