# 24. Transaction Management + SQL
# Implement create order → create order items → process payment → update order status. If any database operation
# fails, roll back the entire transaction.


# customer - customer_id - customer_name - customer_email - account_balance
# product - product_id - product_name - product_price - product_quantity
# order - product_id - customer_id - Ammount - quantity - Status 


import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="mohit@2005"
)


mycursor=mydb.cursor()


def Create_Database():
    mycursor.execute("CREATE DATABASE Transaction")


def Create_Tables():
    mycursor.execute("USE Transaction")
    
    mycursor.execute("CREATE TABLE IF NOT EXISTS Customer (Customer_id INT AUTO_INCREMENT PRIMARY KEY , Customer_name VARCHAR(250), Customer_email VARCHAR(250) ,Account_Balance INT) ")


    mycursor.execute("CREATE TABLE IF NOT EXISTS Product (Product_id INT AUTO_INCREMENT PRIMARY KEY, Product_Name VARCHAR(250) ,Product_Price INT  , Product_quantity INT ) ")



    mycursor.execute("CREATE TABLE IF NOT EXISTS Orders (Order_id INT AUTO_INCREMENT PRIMARY KEY, Product_id INT,Customer_id INT, Quantity INT, Status VARCHAR(250) , FOREIGN KEY (Product_id) REFERENCES Product(Product_id),FOREIGN KEY (Customer_id) REFERENCES  Customer(Customer_id) )")


def Insert_Customer():

    mycursor.execute("USE Transaction")

    sql="INSERT INTO Customer (Customer_id,Customer_name,Customer_email,Account_Balance) VALUES (%s,%s,%s,%s)"
    values=[
        (101,"Mohit","mohit@gmail.com",20000),
        (102,"Rohit","rohit@gmail.com",8000),
        (103,"Keval","keval@gmail.com",15000),
        (104,"Raj","raj@gmail.com",6000),
    ]
    mycursor.executemany(sql,values)
    mydb.commit()



def Insert_Product():

    mycursor.execute("USE Transaction")

    sql="INSERT INTO Product (Product_id,Product_Name,Product_Price,Product_quantity) VALUES (%s,%s,%s,%s)"
    values=[
        (10,"Mouse",200,12),
        (11,"Keyword",1000,15),
        (12,"Monitor",15000,21),
        (13,"Tablet",20000,25),
        (14,"Mobile",20000,20),
    ]
    mycursor.executemany(sql,values)
    mydb.commit()


def Insert_Orders():
    
    mycursor.execute("USE Transaction")

    sql="INSERT INTO Orders (Order_id,Product_id,Customer_id,Quantity,Status)VALUES (%s,%s,%s,%s,%s)"
    values=[
        (201,10,101,1,"Pending"),
    ]
    mycursor.executemany(sql,values)
    mydb.commit()


class Place_Order():
    def __init__(self,Order_id,Product_id,Customer_id,Quantity,Status):
        self.Order_id=Order_id
        self.Product_id=Product_id
        self.customer_id=Customer_id
        self.Quantity=Quantity
        self.Status=Status

        mycursor.execute("USE Transaction")
        mycursor.execute("SELECT Product_Price FROM product Where Product_id=%s",(self.Product_id,))
        ans=mycursor.fetchone()
        self.Product_Price=ans[0]


    def Check_Available_Quantity(self):

        self.sql="SELECT Product_quantity FROM product WHERE product_id=(%s)"
        mycursor.execute("USE Transaction")
        mycursor.execute(self.sql,(self.Product_id,))
        self.ans=mycursor.fetchone()
        if self.Quantity>self.ans[0]:
            print("Quantity Not Available : ")
        else:
            print("Palce Order : Payment Operation  Perform :")
            self.Check_Balance_Available()

    def Check_Balance_Available(self):
        self.sql="SELECT Account_Balance FROM customer WHERE Customer_id=(%s)"
        mycursor.execute("USE Transaction")
        mycursor.execute(self.sql,(self.customer_id,))
        self.Account_balance=mycursor.fetchone()
        if self.Account_balance[0] < (self.Quantity*self.Product_Price):
            print("Insufficient Balance : Account Not Valid Balance : ")
        else:
            print("Payment Done Successfully :")
            self.sql="UPDATE product SET Product_quantity=Product_quantity-%s WHERE Product_Id=%s"
            mycursor.execute("USE Transaction")
            mycursor.execute(self.sql,(self.Quantity,self.Product_id))
            mydb.commit()
            mycursor.execute("UPDATE customer SET Account_Balance=Account_Balance-(%s) WHERE Customer_id=(%s)",((self.Product_Price*self.Quantity),self.customer_id))
            mydb.commit()
            mycursor.execute("INSERT INTO Orders (Order_id,Product_id,Customer_id,Quantity,Status)VALUES (%s,%s,%s,%s,%s)",(self.Order_id,self.Product_id,self.customer_id,self.Quantity,"FulFiled"))
            mydb.commit()
            print("\n--------------------------")
            print(f"Order Id : {self.Order_id}")
            print(f"Product Id : {self.Product_id}")
            print(f"Customer Id : {self.customer_id}")
            print(f"Qunatity : {self.Quantity}")
            print(f"Product Price : {self.Product_Price}")
            print(f"Final Paid Ammount : {self.Product_Price*self.Quantity}")
            print("--------------------------\n")
    
        

    

# Create_Database()
# Create_Tables()
# Insert_Customer()
# Insert_Product()
# Insert_Orders()


My_Order1=Place_Order(204,12,102,1,"Pendding")
My_Order1.Check_Available_Quantity()