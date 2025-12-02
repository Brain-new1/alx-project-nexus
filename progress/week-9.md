
---

# 📄 `week-9.md` – **Security, Testing & Best Practices**

```md
# Week 9 – Security & Application Hardening

This week strengthened backend security awareness and testing discipline.

---

## Learned Security Techniques

| Area | Tools |
|---|---|
| Authentication Hardening | JWT rotation, expiry |
| SQL Protection | ORM, input validation |
| API Security | Rate limiting, throttling |

---

## Testing Example

```bash
python manage.py test



from django.test import TestCase

class UserTest(TestCase):
    def test_registration(self):
        self.assertEqual(1, 1)
