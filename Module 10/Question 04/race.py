import random

class Race:
    def __init__(self,name, distance,cars):
        self.name = name
        self.distance = distance
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            speed_change = random.randint(-10, 15)
            car.accelerate(speed_change)
            car.drive(1)

    def print_status(self):
        print(f"\n{'Reg_name':<15}{'Max speed':<12}{'Current speed':<15}{'Distance':<12}")
        print("-"*60)
        for car in self.cars:
            print(f"\n{car.registration_number:<15}{car.maximum_speed:<12}{car.current_speed:<12}{car.travelled_distance:<12.1f}")


    def race_finished(self):
        for car in self.cars:
            if car.travelled_distance >= self.distance:
                return True
        return False