
# 17. SQL Relationships
# Create customers, orders, order_items, and products.
# Find customer's orders, products in an order,
# order total, and most expensive order.

import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mohit@2005"
)

mycursor = mydb.cursor()


def Create_Database():

    mycursor.execute("CREATE DATABASE IF NOT EXISTS Product")
    mycursor.execute("USE Product")

    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS Customers (
            Customer_Id INT PRIMARY KEY AUTO_INCREMENT,
            Name VARCHAR(100),
            Email VARCHAR(100)
        )
    """)

    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS Products (
            Product_Id INT PRIMARY KEY AUTO_INCREMENT,
            Product_Name VARCHAR(100),
            Price DECIMAL(10,2)
        )
    """)

    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS Orders (
            Order_Id INT PRIMARY KEY AUTO_INCREMENT,
            Customer_Id INT,
            FOREIGN KEY (Customer_Id)
            REFERENCES Customers(Customer_Id)
        )
    """)

    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS Order_Items (
            Item_Id INT PRIMARY KEY AUTO_INCREMENT,
            Order_Id INT,
            Product_Id INT,
            Quantity INT,
            FOREIGN KEY (Order_Id)
            REFERENCES Orders(Order_Id),
            FOREIGN KEY (Product_Id)
            REFERENCES Products(Product_Id)
        )
    """)

    mydb.commit()

    print("Database and Tables Created Successfully!")



def Insert_Fake_Data():

    customers = [
        ('Mohit Patel', 'mohit@gmail.com'),
        ('Keval Shah', 'keval@gmail.com'),
        ('Meet Joshi', 'meet@gmail.com'),
        ('Raj Mehta', 'raj@gmail.com'),
        ('Krish Patel', 'krish@gmail.com'),
        ('Jay Shah', 'jay@gmail.com'),
        ('Dhruv Parmar', 'dhruv@gmail.com'),
        ('Harsh Desai', 'harsh@gmail.com'),
        ('Yash Dave', 'yash@gmail.com'),
        ('Rahul Modi', 'rahul@gmail.com')
    ]

    mycursor.executemany(
        "INSERT INTO Customers (Name, Email) VALUES (%s, %s)",
        customers
    )

    products = [
        ('Laptop', 55000),
        ('Mobile', 25000),
        ('Keyboard', 1200),
        ('Mouse', 500),
        ('Monitor', 12000),
        ('Headphones', 2000),
        ('Printer', 8500),
        ('Tablet', 18000),
        ('Smart Watch', 5000),
        ('USB Drive', 800)
    ]

    mycursor.executemany(
        "INSERT INTO Products (Product_Name, Price) VALUES (%s, %s)",
        products
    )

    orders = [
        (1,), (2,), (3,), (4,), (5,),
        (1,), (6,), (7,), (8,), (9,)
    ]

    mycursor.executemany(
        "INSERT INTO Orders (Customer_Id) VALUES (%s)",
        orders
    )

    order_items = [
        (1, 1, 1),
        (1, 3, 2),
        (2, 2, 1),
        (2, 4, 2),
        (3, 5, 1),
        (3, 6, 1),
        (4, 7, 1),
        (4, 10, 3),
        (5, 8, 1),
        (5, 9, 1),
        (6, 2, 1),
        (6, 6, 2),
        (7, 1, 1),
        (7, 5, 2),
        (8, 3, 3),
        (8, 4, 2),
        (9, 9, 1),
        (9, 10, 2),
        (10, 7, 1),
        (10, 8, 1)
    ]

    mycursor.executemany(
        """
        INSERT INTO Order_Items (Order_Id, Product_Id, Quantity)
        VALUES (%s, %s, %s)
        """,
        order_items
    )

    mydb.commit()


def Customer_Orders():
    mycursor.execute("USE Product")
    mycursor.execute("""SELECT C.Customer_Id,p.Product_Name,OI.Quantity,p.Price FROM customers C INNER JOIN orders O on C.Customer_Id=O.Customer_Id  INNER JOIN order_items OI ON OI.Order_Id=O.Order_Id INNER JOIN products p ON OI.Product_Id=p.Product_Id 
    """)
    myrecord=mycursor.fetchall()
    
    print("\n---------------------")
    print("Customer Order Detail : ")
    print("---------------------\n")
    for i in myrecord:
        for j in i:
            print(j,end=" - ")
        print()


def Order_Total(id):
    mycursor.execute("USE Product")
    mycursor.execute("""
    SELECT O.Order_Id,SUM(OI.Quantity*P.Price) AS Total FROM ORDERS O INNER JOIN ORDER_ITEMS OI ON O.Order_id=OI.Order_id  INNER JOIN PRODUCTS  P ON OI.Product_Id=P.Product_Id WHERE O.Order_Id=%s GROUP BY O.Order_Id;
    """,id)
    my_recoard=mycursor.fetchone()
    print(my_recoard)


def Product_In_Order(id):
    mycursor.execute("USE Product")
    mycursor.execute("""
    SELECT O.Order_Id,P.Product_Id,P.Product_Name,P.Price,OI.Quantity FROM orders O INNER JOIN order_items OI ON o.Order_Id=OI.Order_Id INNER JOIN Products P On P.Product_Id=OI.Product_Id WHERE O.Order_id=%s;         
    """,id)
    my_recoard=mycursor.fetchall()  

    for i in my_recoard:
        print(i)



def Most_Expensive_Order():
    mycursor.execute("USE Product")
    mycursor.execute("""
    SELECT O.Order_Id,SUM(OI.Quantity*P.Price) AS Total FROM ORDERS O INNER JOIN ORDER_ITEMS OI ON O.Order_id=OI.Order_id  INNER JOIN PRODUCTS  P ON OI.Product_Id=P.Product_Id  GROUP BY O.Order_Id ORDER BY Total DESC LIMIT 1;
    """)
    my_recoard=mycursor.fetchone()
    print(my_recoard)
 

Create_Database()
Insert_Fake_Data()

Customer_Orders()
Order_Total([1])
Product_In_Order([1])
Most_Expensive_Order()
