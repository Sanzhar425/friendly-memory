class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def move(self):
        print("Көлік қозғалып жатыр")


class Car(Vehicle):
    def __init__(self, brand, speed, fuel):
        super().__init__(brand, speed)
        self.fuel = fuel

    def move(self):
        print(f"{self.brand} көлігі {self.speed} км/сағ жылдамдықпен қозғалып жатыр")


    def __str__(self):
        return f"{self.brand} көлігі, жылдамдығы: {self.speed} км/сағ, отын: {self.fuel} литр"


    def __add__(self, other):
        if isinstance(other, Car):
            new_brand = f"{self.brand}-{other.brand}"
            new_speed = max(self.speed, other.speed)
            new_fuel = self.fuel + other.fuel
            return Car(new_brand, new_speed, new_fuel)
        return NotImplemented

car1 = Car("Toyota", 120, 50)
car2 = Car("Honda", 150, 40)

car1.move()
car2.move()

new_car = car1 + car2
print(new_car)