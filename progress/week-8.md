
---

# 📄 `week-8.md` – **CI/CD & Deployment Pipelines**

```md
# Week 8 – CI/CD Automations

This week was about automated deployment pipelines.

---

## Goals of CI/CD
- Automatic testing
- Auto build + deployment
- Zero downtime releases

---

## GitHub Actions Example

```yaml
name: Django-Test
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Install Dependencies
        run: pip install -r requirements.txt
      - name: Run Tests
        run: python manage.py test
