# init ConstructorCreate an Employee class with name, salary, and department. Initialize them using init().



class Employee:
    def __init__(self,name,salary,department):
        self.name=name
        self.salary=salary
        self.department=department

    def Print_Detail(self):
        print("\n-----------------------")
        print(f"Employee Name : {self.name}")
        print(f"Employee Salary : {self.salary}")
        print(f"Employee Department : {self.department}")
        print("-----------------------\n")



Emp1=Employee("Mohit",21000,"IT")
Emp2=Employee("Keval",20000,"IT")
Emp3=Employee("Raj",30000,"Management")


Emp1.Print_Detail()
Emp2.Print_Detail()
Emp3.Print_Detail()