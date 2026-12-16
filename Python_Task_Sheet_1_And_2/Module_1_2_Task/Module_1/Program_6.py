# InheritanceCreate Person as a parent class with Student and Teacher child classes. Give Person common attributes and let eachchild have its own method.



class Person:
    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address


class Teacher(Person):

    def __init__(self,name,age,address,subject,salary):
        super().__init__(name,age,address)
        self.subject=subject
        self.salary=salary

    def Print_Detail(self):
        print("\n------------------------") 
        print(f"Teacher Name : {self.name}")
        print(f"Teacher Age  : {self.age}")
        print(f"Teacher Address  : {self.address}")
        print(f"Subject : {self.subject}")
        print(f"Salary : {self.salary}")
        print("------------------------\n") 


class Student(Person):
    
    def __init__(self,name,age,address,school,fee):
        super().__init__(name,age,address)
        self.school=school
        self.fee=fee

    def Print_Detail(self):
        print("\n--------------------")
        print(f"Student Name : {self.name}")
        print(f"Student Age : {self.age}")
        print(f"Student Address : {self.address}")
        print(f"Student School Name : {self.school}")
        print(f"Student School  Fee : {self.fee}")
        print("--------------------\n")



Teacher1=Teacher("Mohit",21,"APC-Rajkot","Web Technology",21000)
Teacher1.Print_Detail()


Student1=Student("Keval","14","Rajkot","ABC",12000)
Student1.Print_Detail()