# super()Create Employee → Developer → SeniorDeveloper and use super() to initialize parent attributes.



class Employe:
    def __init__(self,name,age):
        self.emp_name=name
        self.age=age


class Developer(Employe):
    def __init__(self,name,age,technology,salary):
        super().__init__(name,age)
        self.technology=technology
        self.salary=salary


class SeniorDeveloper(Developer):
    def __init__(self,name,age,technology,salary,project):
        super().__init__(name,age,technology,salary)
        self.project=project

    def Print_Detail(self):
        print("\n-------------------------------")
        print(f"Name : {self.emp_name}")
        print(f"Age : {self.age}")
        print(f"Technology  : {self.technology}")
        print(f"Salary  : {self.salary}")
        print(f"Project  : {self.project}")
        print("-------------------------------\n")


s1=SeniorDeveloper("mohit",21,"Backend",21000,5)
s1.Print_Detail()
