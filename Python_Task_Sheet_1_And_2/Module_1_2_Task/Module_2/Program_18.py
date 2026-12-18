# 18. OOP + SQL Relationships
# Create Customer, Order, OrderItem, and Product objects loaded from SQL so customer.orders, order.items, and item.product work.

import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="mohit@2005"
)

mycursor=mydb.cursor()

def Create_Database():
    mycursor.execute("""CREATE DATABASE IF NOT EXISTS Product_2""")


def Create_Table():
    mycursor.execute("""USE Product_2""")
    mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Customers(
    Customer_id INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100),
    Email VARCHAR(100)
    )
    """)

    mydb.commit()

    mycursor.execute("""
    CREATE  TABLE IF NOT EXISTS Products(
    Product_Id INT PRIMARY KEY AUTO_INCREMENT,
    Product_Name VARCHAR(100),
    Price DECIMAL(10,2)
    )
    """)

    mydb.commit()

    mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Orders(
       Order_id INT PRIMARY KEY AUTO_INCREMENT,
       Customer_id INT,
       Order_date DATE,
       FOREIGN KEY(Customer_id) REFERENCES Customers(Customer_id)
    )    
    """)

    mydb.commit()

    mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Order_item(
    Order_Item_id INT PRIMARY KEY AUTO_INCREMENT,
    Order_id INT,
    Product_Id INT,
    Quantity INT,
    FOREIGN KEY (Order_id) REFERENCES Orders(Order_id),
    FOREIGN KEY(Product_Id) REFERENCES Products(Product_Id)
    )    
    """)

    mydb.commit()




def Insert_Data():

    mycursor.execute("USE Product_2")

    mycursor.executemany("""
    INSERT INTO Customers (Name,Email) VALUES (%s,%s) 
    """,[
        ("Mohit Patel","Mohit@gmail.com"),
        ("Raj Roi","Raj@gmail.com"),
        ("Keval Maheta","Keval@gmail.com"),
        ("Vivek Patel","Vivek@gmail.com"),
        ("Rohit Joshi","Rohit@gmail.com")
    ])

    mycursor.executemany("""
    INSERT INTO Products (Product_Name,Price) VALUES (%s,%s)
    """,
    [
        ("Laptop",55000),
        ("Mouse",500),
        ("Keyboard",1200),
        ("Monitor",5000),
        ("HeadPhone",1100)
    ]
    )


    mycursor.executemany("""
    INSERT INTO Orders (Customer_id,Order_date) VALUES (%s,%s)
    """,
    [
        (1,"2026-12-01"),
        (2,"2026-12-02"),
        (3,"2026-12-03"),
        (4,"2026-12-04"),
        (5,"2026-12-05")
    ]
    )


    mycursor.executemany("""
    INSERT INTO Order_item(Order_id,Product_id,Quantity) VALUES(%s,%s,%s)
    """,
    [
        (1,1,1),
        (1,2,2),
        (2,3,1),
        (3,4,2),
        (4,5,2),
    ]
    )

    mydb.commit()

    print("All Data Record Successfullyy :")


# Create_Database()
# Create_Table()  
# Insert_Data()


class Product:
    
    def __init__(self,product_id,product_name,price):
        self.product_id=product_id
        self.product_name=product_name
        self.price=price


    def __str__(self):
        return f"{self.product_name} : {self.price}"


class OrderItem:
    def __init__(self,Order_Item_id,quantity,product):
        self.Order_Item_id=Order_Item_id
        self.quantity=quantity
        self.product=product


class Order:

    def __init__(self,order_id,order_date):
        self.order_id=order_id
        self.order_date=order_date

        self.item=[]


class customer:
    def __init__(self,customer_id,name,email):
        self.customer_id=customer_id
        self.name=name
        self.email=email

        self.orders=[]





def Get_Customer_Data(id):
    mycursor.execute("""USE Product_2""")
    mycursor.execute("""
    SELECT * FROM Customers WHERE Customer_id=%s""",(id,)
    )


    # Get Customer Table Data --> Customer.id + Customer.name + Customer.email

    myrecord_1=mycursor.fetchone()
    customer_1=customer(myrecord_1[0],myrecord_1[1],myrecord_1[2])

    print("\n------------------------------------------")
    print("Customer  id : " ,customer_1.customer_id)
    print("Customer  Name : " , customer_1.name)
    print("Customer  Email : " ,customer_1.email)
    print("------------------------------------------\n")

    # Get Order Table Data --> Order.id + Order.date

    mycursor.execute("""SELECT * FROM Orders WHERE Customer_id=%s""",(1,))
    myrecord_1=mycursor.fetchall()

    for i in myrecord_1:
        order=Order(i[0],i[2])    

    
    print("\n------------------------------------------")
    print("Order Id : ",order.order_id)
    print("Order Date : ",order.order_date)
    print("------------------------------------------\n")

    # Get Order Items Detail + Product Detail

    mycursor.execute("""
    SELECT P.Product_Id,P.Product_Name,P.Price,OI.Order_item_id,OI.quantity FROM Products P INNER JOIN Order_item OI ON P.Product_Id=OI.Product_Id
    """)

    myrecord_1=mycursor.fetchall()

    for i in myrecord_1:
        Pro1=Product(i[0],i[1],i[2])
        OI=OrderItem(i[3],i[4],i)

        print("\n------------------------------")
        print("Product Id :",i[0]) 
        print("Product Name : ",i[1]) 
        print("Product Price :",i[2])  
        print("Order Item Id : ",i[3])  
        print("Order Quantity : ",i[4])   
        print("------------------------------\n")



Get_Customer_Data(1)



mycursor.close()
mydb.close()


