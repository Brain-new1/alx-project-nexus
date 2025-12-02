# 🐍 Python Basics — Lesson Notes

Python is a high-level programming language used for backend development, data analysis, AI, and automation.

---

# 🐍 Python Basics — Programming Foundation

Python is a powerful, beginner-friendly programming language widely used in:

✔ Backend Development (Django / Flask / FastAPI)  
✔ Data Science & Machine Learning  
✔ Automation & Scripting  
✔ APIs, DevOps, Cybersecurity and more  

This file summarizes core Python fundamentals with clean examples.

---

## 1️⃣ Variables & Data Types

```python
name = "Andrea"
age = 22
height = 5.9
is_student = True
skills = ["Python", "Django", "Git"]



## 1️⃣ Basic Syntax

```python
name = "Andrea"
age = 22
print(name, age)


Data Types
Type	Example
int	10
float	10.5
string	"Hello"
list	[1,2,3]
tuple	(1,2,3)
dict	{"name":"Andrea"}


3️⃣ Conditions
if age >= 18:
    print("Adult")
else:
    print("Minor")



    4️⃣ Loops
for i in range(5):
    print(i)

while age > 0:
    age -= 1



5️⃣ Functions
def greet(name):
    return f"Hello {name}"

print(greet("Andrea"))



6️⃣ OOP Example
class Person:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"My name is {self.name}"

p = Person("Andrea")
print(p.speak())
