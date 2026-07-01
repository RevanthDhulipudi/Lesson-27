class vehicles:
    def __init__(self,name,max_speed,mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(vehicles):
    pass

obj = Bus("School Volvo",180,12)
print("The Vehical Name is",obj.name)
print("The Max Speed of the Vehicle",obj.max_speed)
print("The Mileage of the Vehicle",obj.mileage)