class Vehicle:
    def __init__(self, name, fare):
        self.name = name
        self.fare = fare
class Bus(Vehicle):
    def __init__(self, name, fare):
        super().__init__(name, fare)

    def total_fare(self, passengers=1):
        return self.fare * passengers
total_fare = 0
num_buses = int(input("How many buses did the student travel? "))
for i in range(num_buses):
    bus_name = input(f"Enter name of bus {i+1}: ")
    bus_fare = float(input(f"Enter fare for bus {i+1}: "))
    
    bus = Bus(bus_name, bus_fare)
    total_fare += bus.total_fare()
print("Total fare for the student:", total_fare)
