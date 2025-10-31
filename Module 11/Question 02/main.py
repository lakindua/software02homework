from car import ElectricCar,GasolineCar

car1 = ElectricCar("ABC-15",180,52.5)
car2 = GasolineCar("ACD-123",165,32.3)

car1.accelerate(25)
car2.accelerate(20)

car1.drive(3)
car2.drive(3)

print(f"Electric car travelled distance: {car1.travelled_distance} km")
print(f"Gasoline car travelled distance: {car2.travelled_distance} km")