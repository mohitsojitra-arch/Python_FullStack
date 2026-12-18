import mysql.connector
from abc import ABC, abstractmethod


mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mohit@2005",
    database="USERS"
)

mycursor = mydb.cursor()


class Users:

    def __init__(self, id=None, name=None, age=None, city=None):
        self.id = id
        self.name = name
        self.age = age
        self.city = city

    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}, Age: {self.age}, City: {self.city}"


class UsersRepository(ABC):

    @abstractmethod
    def Create(self):
        pass

    @abstractmethod
    def Add_Data(self, Record):
        pass

    @abstractmethod
    def Get_By_Id(self, id):
        pass

    @abstractmethod
    def Get_All(self):
        pass

    @abstractmethod
    def Update(self, Users):
        pass

    @abstractmethod
    def Delete(self, id):
        pass


class InMemoryUsers(UsersRepository):

    def Create(self):

        sql = """
        CREATE TABLE IF NOT EXISTS Users (
            Id INT AUTO_INCREMENT PRIMARY KEY,
            Name VARCHAR(255),
            Age INT,
            City VARCHAR(255)
        )
        """

        mycursor.execute(sql)
        mydb.commit()

        print("Table Created Successfully")


    def Add_Data(self, Record):

        sql = """
        INSERT INTO Users (Name, Age, City)
        VALUES (%s, %s, %s)
        """

        mycursor.executemany(sql, Record)
        mydb.commit()

        print("Records Inserted Successfully")


    def Get_By_Id(self, id):

        sql = "SELECT * FROM Users WHERE Id = %s"

        mycursor.execute(sql, (id,))

        record = mycursor.fetchone()

        if record:
            print(record)
        else:
            print("User Id Wrong Input : ")


    def Get_All(self):
        sql = "SELECT * FROM Users"
        mycursor.execute(sql)
        records = mycursor.fetchall()

        if records:
            for i in records:
                print("----------------------")
                print(i)
                print("----------------------")
        else:
            print("User Not Fount : ")


    def Update(self, Users):
        sql = """
        UPDATE Users
        SET Name = %s, Age = %s, City = %s
        WHERE Id = %s
        """

        variable = (
            Users.name,
            Users.age,
            Users.city,
            Users.id
        )

        mycursor.execute(sql, variable)
        mydb.commit()

        if mycursor.rowcount > 0:
            print("User Updated Successfully")
        else:
            print("User Not Found")


    def Delete(self, id):

        sql = "DELETE FROM Users WHERE Id = %s"

        mycursor.execute(sql, id)
        mydb.commit()

        if mycursor.rowcount > 0:
            print("User Deleted Successfully")
        else:
            print("User Not Found")


obj1 = InMemoryUsers()


obj1.Create()


obj1.Add_Data([
    ('Mohit', 21, 'Rajkot'),
    ('Keval', 20, 'Surat'),
    ('Meet', 18, 'Gondal'),
    ('Raj', 12, 'Ahmedabad'),
    ('Hit', 21, 'Rajkot')
])


obj1.Get_By_Id(100)


obj1.Get_All()


user = Users(1, 'Mohit Patel', 22, 'Jamnagar')
obj1.Update(user)


obj1.Delete([2])


mycursor.close()
mydb.close()