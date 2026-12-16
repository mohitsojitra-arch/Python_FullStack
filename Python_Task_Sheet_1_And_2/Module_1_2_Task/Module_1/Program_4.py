# Instance, Class & Static MethodsAdd display_info() as an instance method, change_company() as a class method, and is_valid_salary() as a staticmethod to Employee.


class Employee:

    Company_name="ABC"

    def __init__(self,name,salary,depatment):
        self.name=name
        self.salary=salary
        self.depatment=depatment

    #  Instance Method 
    def Display_Info(self):
        print("\n-----------------------------")
        print(f"Employe Name : {self.name}")
        print(f"Employe Age : {self.salary}")
        print(f"Employe Department : {self.depatment}")
        print(f"Company Name : {self.Company_name}")
        print("-----------------------------\n")


    # Class Method 
    @classmethod
    def Change_Company(cls):
        print("Enter New Company Name :")
        new_name=input()

        cls.Company_name=new_name

    
    # Static Method 

    @staticmethod
    def Is_Valid_Salary(salary):
        if salary < 0:
            return "Negative Salary :"
        else:
            return "Valid Salary :"



Emp1=Employee("Mohit",-20000,"IT")


# Instance Method Not Call Using Class Name Show in Error 
Emp1.Display_Info()
# Employee.Display_Info()  


# Class Method Call Using Object and Class Name 
Employee.Change_Company()
Emp1.Change_Company()
Emp1.Display_Info()

# Static Method Call Using Object and Class Name Directly
print(Emp1.Is_Valid_Salary(Emp1.salary))
print(Employee.Is_Valid_Salary(Emp1.salary))

