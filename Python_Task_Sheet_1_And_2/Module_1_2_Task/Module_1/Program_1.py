# Classes & ObjectsCreate a Student class with name, age, and course. Create 3 objects and display their information.


class Student:
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course

    def Show_Student_Detail(self):
        print("\n--------------------------")
        print(f"Student Name : {self.name}")
        print(f"Student Age  : {self.age}")
        print(f"Student Course : {self.course}")
        print("--------------------------\n")




stu1=Student("Mohit",21,"MCA")
stu2=Student("Rohit",20,"BCA")
stu3=Student("Keval",19,"BBA")


stu1.Show_Student_Detail()
stu2.Show_Student_Detail()
stu3.Show_Student_Detail()