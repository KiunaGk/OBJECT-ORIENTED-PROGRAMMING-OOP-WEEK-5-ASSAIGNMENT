# Polymorphism Challenge 🎭

class Vehicle:
    def move(self):
        print("This vehicle moves in some way.")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky...")

class Boat(Vehicle):
    def move(self):
        print("🛥️ Sailing on the water...")

class Bicycle(Vehicle):
    def move(self):
        print("🚲 Pedaling on the street...")

# Demonstration of polymorphism
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat(), Bicycle()]
    
    for v in vehicles:
        v.move()
