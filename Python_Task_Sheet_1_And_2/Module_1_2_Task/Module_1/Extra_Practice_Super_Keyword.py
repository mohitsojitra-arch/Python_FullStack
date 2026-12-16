class A:
    mobile_num=1234567898

    def __init__(self,name,age):
        self.name=name
        self.age=age

    
class B(A):
    def __init__(self,name,age,salary):
        super().__init__(name,age)
        self.salary=salary

    def Print_Detail(self):
        print("\n---------------------")
        print(f"Name : {self.name}")
        print(f"Salary : {self.age}")
        print(f"Salary : {self.salary}")
        print(f"Mobile Number  : {self.mobile_num}")
        print(f"Mobile Number  : {super().mobile_num}")
        print("---------------------\n")



b1=B("Mohit",21,21000)
b1.Print_Detail()