from car import Car

car1 = Car('ABC-123', 142)

print(f"""Registration: {car1.registration_number}
Max speed: {car1.maximum_speed}
Current speed: {car1.current_speed}
Travelled distance: {car1.travelled_distance}""")

car1.current_speed = 60
car1.drive(1.5)

print(car1.travelled_distance)