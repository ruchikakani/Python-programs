class Vehicle:
    def __init__(self, speed, fuel):
        self.speed = speed
        self.fuel = fuel

    def describe(self):
        print("Vehicle_Speed:", self.speed, "Fuel_km/h:", self.fuel)
        print()

class Car(Vehicle):
    def describe(self):
        print("Car_Speed:", self.speed, "Fuel_km/h:", self.fuel)
        
class Motorcycle(Vehicle):
    def describe(self):
        print("Motorcycle_Speed:", self.speed, "Fuel_km/h:", self.fuel)
        print()

vehicles = [
    Car(120, "Petrol"),
    Motorcycle(80, "Petrol"),
    Car(100, "Diesel"),
    Motorcycle(90, "Petrol")
]

for vehicle in vehicles:
    vehicle.describe()