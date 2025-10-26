import random
from race import Race
from car import Car

cars = []
for i in range(10):
    registration_number = f"ABC-{i+1}"
    maximum_speed = random.randint(100, 200)
    cars.append(Car(registration_number, maximum_speed))

race = Race("Grand Demolition Derby", 8000, cars)

hours = 0
while not race.race_finished():
    race.hour_passes()
    hours += 1
    if hours % 10 == 0:
        print(f"\nAfter {hours} hours:")
        race.print_status()

print("\n The race has finished! Final results:")
race.print_status()