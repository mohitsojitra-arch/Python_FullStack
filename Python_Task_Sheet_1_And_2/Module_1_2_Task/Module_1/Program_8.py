# CompositionCreate Car containing an Engine object. Car should use composition instead of inheriting from Engine.


class Engine:
    def __init__(self,capacity):
        self.capacity=capacity

    def show(self):
        return "Engine Capacity : "+self.capacity
    


class Car:
    def __init__(self,carname,capacity):
        self.carname=carname
        self.capacity=Engine(capacity)


    def Detail(self):
        capacity_status=self.capacity.show()
        print("\n--------------------------------------")
        print(f"Car Name : {self.carname} Car Capacity : {capacity_status}")
        print("--------------------------------------\n")



car1=Car("BMW","Extra High")
car1.Detail()