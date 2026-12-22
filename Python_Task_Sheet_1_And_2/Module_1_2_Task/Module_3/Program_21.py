# 21. SOLID Refactoring
# Refactor a large OrderService that handles orders, payments, emails, database operations, and discounts using SRP,
# OCP, and DIP.

import mysql.connector
from abc import ABC,abstractmethod


mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="mohit@2005"
)


mycursor=mydb.cursor()


def Create_Database():
    mycursor.execute("CREATE DATABASE IF NOT EXISTS SOLID_1")


def Create_Customer_Table():
    mycursor.execute("USE SOLID_1")
    mycursor.execute("CREATE TABLE IF NOT EXISTS Customer (Customer_Id INT AUTO_INCREMENT PRIMARY KEY,Customer_Name VARCHAR(250),Customer_Email VARCHAR(250))")

def Create_Product_Table():
    mycursor.execute("USE SOLID_1")
    mycursor.execute("CREATE TABLE IF NOT EXISTS Product (Product_Id INT AUTO_INCREMENT PRIMARY KEY,Product_Name VARCHAR(250),Quantity INT,Ammount INT)")

def Create_Order_Table():
    mycursor.execute("USE SOLID_1")
    mycursor.execute("CREATE TABLE IF NOT EXISTS Oders(Order_Id INT AUTO_INCREMENT PRIMARY KEY,Product_Id INT,Customer_id INT,Quantity INT, Ammount INT , FOREIGN KEY (Product_Id)REFERENCES Product(Product_Id) ,  FOREIGN KEY (Customer_id) REFERENCES Customer(Customer_id))")


def Insert_Data_Customer():
    mycursor.execute("USE SOLID_1")
    sql="INSERT INTO Customer (Customer_id,Customer_name,Customer_Email) VALUES (%s,%s,%s)"
    values=[
        (101,"Mohit","mohit@gmail.com"),
        (102,"Keval","keval@gmail.com"),
        (103,"Raj","raj@gmail.com"),
    ]
    mycursor.executemany(sql,values)
    mydb.commit()


def Insert_Data_Product():
    mycursor.execute("USE SOLID_1")
    sql="INSERT INTO Product (Product_Id,Product_Name,Quantity,Ammount) VALUES (%s,%s,%s,%s)"
    values=[
        (1,"Mouse",10,400),
        (2,"Keyword",12,600),
        (3,"Monitor",10,10000)
    ]
    mycursor.executemany(sql,values)
    mydb.commit()


def Insert_Data_Order(order_id,product_id,customer_id,Quantity,Ammount):
    mycursor.execute("USE SOLID_1")
    sql="INSERT INTO Oders(Order_id,Product_Id,Customer_id,Quantity,Ammount) VALUES (%s,%s,%s,%s,%s)"
    values=(order_id,product_id,customer_id,Quantity,Ammount)
    mycursor.execute(sql,values)
    mydb.commit()



# Create_Database()
# Create_Customer_Table()
# Create_Product_Table()
# Create_Order_Table()


# Insert_Data_Customer()
# Insert_Data_Product()
# Insert_Data_Order()




# SOLD Pattern 


#  SRP + OCP + DIP.


class Orders:
    def __init__(self,Order_id,Product_id,Customer_id,Quantity,Ammount):
        self.Order_id=Order_id
        self.Product_id=Product_id
        self.Customer_id=Customer_id
        self.Quantity=Quantity
        self.Ammount=Ammount

        def Print_Order_Detail(self):
            print("\n---------------------------")
            print(f"Order Id : {self.Order_id}")
            print(f"Product Id : {self.Product_id}")
            print(f"Customer Id : {self.Customer_id}")
            print(f"Quantity  : {self.Quantity}")
            print(f"Ammount  : {self.Ammount}")
            print("---------------------------\n")


# -----------------------------------------

class Discount(ABC):
    @abstractmethod
    def Calculate_Discount(self,Ammount,Quantity):
        pass


class No_Discount(Discount):
    def Calculate_Discount(self,Ammount,Quantity):
       return  Ammount*Quantity
    


class Normal_Discount(Discount):
    def Calculate_Discount(self,Ammount,Quantity):
        return (Ammount*Quantity)-((Ammount*Quantity)/(10))


class Premium_Discount(Discount):
    def Calculate_Discount(self,Ammount,Quantity):
        return (Ammount*Quantity)-((Ammount*Quantity)/(20))



# -------------------------------------

class Payment(ABC):
    @abstractmethod
    def Pay(self):
        pass


class Card_Payment(Payment):
    def Pay(self):
        print("Card Payment Done Successfully :")

class GooglePay_Payment(Payment):
    def Pay(self):
        print("Google Payment Done Successfully : ")

class PhonePay_Payment(Payment):
    def Pay(self):
        print("PhonePay Payment Done Successfully : ")


class UPI_Payment(Payment):
    def Pay(self):
        print("UPI Payment Done Successfully : ")

# -----------------------------------


class Send_Email:
    def Email(self):
        print("Email Notification Send On Register E-mail ID  :")


# -------------------------------------
# DIP 



class Final_Order:
    def __init__(self,Order_Obj,Discount_Obj,Payment_Obj,Send_Email_Obj):
        print("\n----------------------------------------------")
        self.Order_id=Order_Obj.Order_id
        self.Product_id=Order_Obj.Product_id
        self.Customer_id=Order_Obj.Customer_id
        self.Quantity=Order_Obj.Quantity
        self.Ammount=Order_Obj.Ammount

        self.Discount_Obj=Discount_Obj
        self.Payment_Obj=Payment_Obj
        self.Send_Email_Obj=Send_Email_Obj

        self.final_Ammount_After_Discount=self.Discount_Obj.Calculate_Discount(self.Ammount,self.Quantity)
        self.Payment_Obj.Pay()
        self.Send_Email_Obj.Email()



        # order_id,product_id,customer_id,Quantity,Ammount
        Insert_Data_Order(self.Order_id,self.Product_id,self.Customer_id,self.Quantity,self.final_Ammount_After_Discount)
        print("----------------------------------------------\n")


Order1=Orders(202,1,101,2,400)
Discount1=Normal_Discount()
Payment1=UPI_Payment()
emai1=Send_Email()


F1=Final_Order(Order1,Discount1,Payment1,emai1)
