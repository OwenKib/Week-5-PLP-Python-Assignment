# Python OOP Assignments 🐍  

This repository contains solutions for **Week 5 OOP assignments** focusing on **classes, inheritance, encapsulation, and polymorphism**.  

---

## 📌 Assignment 1: Design Your Own Class 🏗️  

### Task
- Create a class representing anything you like (Smartphone, Book, Superhero, etc.).  
- Add attributes and methods to bring it to life.  
- Use a constructor (`__init__`) to initialize unique values for each object.  
- Add an inheritance layer to explore **polymorphism** and **encapsulation**.  

### Example (Smartphone Class)
```python
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)
        self.storage = storage
        self.__battery = battery   # encapsulation

    def get_battery(self):
        return f"Battery: {self.__battery}%"

    def device_info(self):  # polymorphism
        return f"{self.brand} {self.model} with {self.storage}GB storage"
