import random
from car_q4 import Car

cars = []
for i in range(10):
    registration_number = f"ABC-{i+1}"
    maximum_speed = random.randint(100, 200)
    cars.append(Car(registration_number, maximum_speed))

hour = 0
race_finished = False

while not race_finished:
    hour += 1
    for car in cars:
        speed_change = random.randint(-10, 15)
        car.accelerate(speed_change)
        car.drive(1)

        if car.travelled_distance >= 10000:
            race_finished = True
            winning_car = car
            break

print(f"\nRace finished in {hour} hours!")

print(f"{'Registration':<12} {'Max Speed':<12} {'Current Speed':<15} {'Distance Travelled (km)':<25}")
print("-" * 70)

for car in cars:
    print(f"{car.registration_number:<12} {car.maximum_speed:<12} {car.current_speed:<15} {car.travelled_distance:<25.1f}")



