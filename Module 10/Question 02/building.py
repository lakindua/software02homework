from elevator import Elevator

class Building:
    def __init__(self,top,bottom,num_elevators):
        self.top = top
        self.bottom = bottom
        self.num_elevators = num_elevators
        self.elevators = [Elevator(bottom, top) for _ in range(num_elevators)]
        print(f"Building initialized with {num_elevators} elevators.\n")

    def run_elevator(self, elevator_number, target_floor):
        if elevator_number < 1 or elevator_number > len(self.elevators):
            print("Invalid elevator number!")
            return

        print(f"Running Elevator {elevator_number} to floor {target_floor}")
        elevator = self.elevators[elevator_number - 1]
        elevator.go_to_floor(target_floor)

