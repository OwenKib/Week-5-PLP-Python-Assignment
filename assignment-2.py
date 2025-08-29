class Car:
    def move(self):
        print("Driving")

class Plane:
    def move(self):
        print("Flying")

class Boat:
    def move(self):
        print("Sailing")

class Bike:
    def move(self):
        print("Cycling")

# --- Demonstrating Polymorphism ---
vehicles = [Car(), Plane(), Boat(), Bike()]

for v in vehicles:
    v.move()  
