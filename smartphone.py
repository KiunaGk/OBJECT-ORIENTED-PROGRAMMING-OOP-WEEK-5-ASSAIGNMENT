# Smartphone class assignment 

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        # Public attributes
        self.brand = brand
        self.model = model

        # Protected attribute
        self._storage = storage

        # Private attribute
        self.__battery = battery  

    # Method to display phone details
    def phone_info(self):
        return f"{self.brand} {self.model} with {self._storage}GB storage."

    # Encapsulation: controlled access to private battery
    def get_battery(self):
        return f"Battery level: {self.__battery}%"

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        return f"Charged! New battery: {self.__battery}%"


# Inheritance Example
class Smartwatch(Smartphone):
    def __init__(self, brand, model, storage, battery, strap_type):
        super().__init__(brand, model, storage, battery)
        self.strap_type = strap_type

    def phone_info(self):
        return f"{self.brand} {self.model} Smartwatch with {self._storage}GB storage and {self.strap_type} strap."


# Testing the classes
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "Galaxy S22", 256, 80)
    print(phone1.phone_info())
    print(phone1.get_battery())
    print(phone1.charge(15))

    watch1 = Smartwatch("Apple", "Watch Series 7", 32, 65, "Leather")
    print(watch1.phone_info())
    print(watch1.get_battery())
