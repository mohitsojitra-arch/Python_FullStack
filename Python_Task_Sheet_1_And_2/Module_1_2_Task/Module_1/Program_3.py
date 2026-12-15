# Instance vs Class VariablesAdd a class variable company_name to Employee. Create multiple employees and demonstrate the differencebetween instance and class variables.


class Employee:

    Company_name="ABC"   # Class Variable

    def __init__(self,name,salary,department):
        self.name=name     # Instsnce Variable 
        self.salary=salary
        self.department=department

    def Print_Detail(self):
        print("\n--------------------------")
        print(f"Employee Name : {self.name}")
        print(f"Employee Salary : {self.salary}")
        print(f"Employee Department : {self.department}")
        print(f"Employee Company Name : {self.Company_name}")
        print("--------------------------\n")


Emp1=Employee("Mohit",21000,"IT")
Emp2=Employee("Rohit",15000,"IT")
Emp3=Employee("Keval",30000,"Management")

Emp1.Print_Detail()
Emp2.Print_Detail()
Emp3.Print_Detail()

print(Emp1.Company_name)
print(Emp2.Company_name)
print(Emp3.Company_name)
