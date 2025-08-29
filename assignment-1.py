# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Child class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # call parent constructor
        self.storage = storage
        self.__battery = battery   # encapsulated

    # Example of encapsulation
    def get_battery(self):
        return f"Battery: {self.__battery}%"

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        return f"Charged! {self.__battery}% battery now."

    # Example of polymorphism
    def device_info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage"

# Another child class
class Tablet(Device):
    def __init__(self, brand, model, screen_size):
        super().__init__(brand, model)
        self.screen_size = screen_size

    def device_info(self):
        return f"{self.brand} {self.model} with {self.screen_size}-inch screen"

# --- Testing the classes ---
phone = Smartphone("Samsung", "Galaxy S23", 256, 80)
tablet = Tablet("Apple", "iPad Pro", 12.9)

print(phone.device_info())   # Overridden method
print(phone.get_battery())   # Encapsulation example
print(phone.charge(15))      # Charging phone
print(tablet.device_info())  # Polymorphism in action
