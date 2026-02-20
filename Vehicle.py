class BMW:
    def fuel_type(self):
        print("BMW uses Petrol")

    def max_speed(self):
        print("Max speed of BMW is 250 km/h")

class Ferrari:
    def fuel_type(self):
        print("Ferrari uses Petrol + Hybrid options")

    def max_speed(self):
        print("Max speed of Ferrari is 350 km/h")

def car_details(car):
    car.fuel_type()
    car.max_speed()
bmw_car = BMW()
ferrari_car = Ferrari()

print("Details of BMW:")
car_details(bmw_car)
print("\nDetails of Ferrari:")
car_details(ferrari_car)