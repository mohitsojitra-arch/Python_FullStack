# 25. Advanced SQL
# Using the e-commerce database, write queries for top 5 customers by spending, top 5 products by sales, monthly revenue, customers who never ordered, products never purchased, and average order value.

# Customers --> Customer_id,Customer_name,Customer_email
# Products --> Product_id,Product_name,Product_price,Product_Quantity
# Orders  --> Order_id,Customer_id,Product_id,Quantity,Data,Final_Ammount


import mysql.connector


mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="mohit@2005"
)


mycursor=mydb.cursor()


def Create_Database():
    mycursor.execute("CREATE DATABASE IF NOT EXISTS Program_25_DB")



def Create_Tables():
    mycursor.execute("USE Program_25_DB")
    mycursor.execute("CREATE TABLE IF NOT EXISTS Customers (Customer_id INT AUTO_INCREMENT PRIMARY KEY,Customer_name VARCHAR(250),Customer_email VARCHAR(250))")

    mydb.commit()

    mycursor.execute("CREATE TABLE IF NOT EXISTS Products (Product_id INT AUTO_INCREMENT PRIMARY KEY, Product_name VARCHAR(250) , Product_price VARCHAR(250),Product_Quantity INT)")

    mydb.commit()


    mycursor.execute("CREATE TABLE IF NOT EXISTS Orders (Order_id INT AUTO_INCREMENT PRIMARY KEY , Customer_id INT,Product_id INT,Quantity INT,Date DATE, Ammount INT,FOREIGN KEY (Customer_id) REFERENCES Customers(Customer_id), FOREIGN KEY (Product_id) REFERENCES Products(Product_id))")

    mydb.commit()




def Insert_Customer():
    mycursor.execute("USE Program_25_DB")
    
    sql="INSERT INTO Customers (Customer_id,Customer_name,Customer_email) VALUES (%s,%s,%s)"
    values=[
        (101,"Mohit","mohit@gmail.com"),
        (102,"Raj","raj@gmail.com"),
        (103,"Rohit","rohit@gmail.com"),
        (104,"Keval","keval@gmail.com"),
        (105,"Heet","heet@gmail.com"),
        (106,"Om","om@gmail.com"),
        (107,"Pinak","pinak@gmail.com"),
        (108,"Darshit","darshit@gmail.com"),
        (109,"Raju","raju@gmail.com"),
    ]

    mycursor.executemany(sql,values)
    mydb.commit()


def Insert_Product():
    mycursor.execute("USE Program_25_DB")

    sql="INSERT INTO Products (Product_id,Product_name,Product_price,Product_Quantity) VALUES (%s,%s,%s,%s)"
    values=[
        (11,"Keyword",500,12),
        (12,"Mouse",250,19),
        (13,"Monitor",8000,22),
        (14,"HHD",7000,16),
        (15,"SSD",10000,30),
        (16,"CPU",20000,28),
        (17,"Phone",15000,24),
        (18,"Tablet",22000,34),
    ]
    mycursor.executemany(sql,values)
    mydb.commit()


def Insert_Orders():
    mycursor.execute("USE Program_25_DB")

    sql="INSERT INTO Orders (Order_id,Customer_id,Product_id,Quantity,Date,Ammount) VALUES (%s,%s,%s,%s,%s,%s)"
    values=[
        (201,101,11,3,"2026-10-21",3*500),
        (202,101,12,2,"2026-10-20",1*250),
        (203,101,13,2,"2026-10-18",2*8000),
        (204,101,14,4,"2026-10-11",4*7000),
        (205,101,15,4,"2026-10-11",4*10000),
        
        (206,102,14,1,"2026-10-08",1*7000),
        (207,102,14,2,"2026-10-12",2*7000),
        (208,102,15,1,"2026-10-18",1*10000),


        (209,103,11,1,"2026-10-20",1*500),
        (210,103,12,2,"2026-10-26",2*250),
        (211,103,13,1,"2026-10-29",1*8000),
        (212,103,14,1,"2026-10-30",1*7000),
        
        
        (213,104,11,1,"2026-10-12",1*500),
        (214,104,12,2,"2026-10-17",2*250),
        
        
        (215,105,13,2,"2026-10-10",2*8000),
        
        (216,106,14,3,"2026-10-06",3*7000),


        (217,101,11,3,"2026-09-21",3*500),
        (218,101,12,2,"2026-09-20",1*250),
        (219,101,13,2,"2026-09-18",2*8000),
        (220,101,14,4,"2026-08-11",4*7000),
        (221,101,15,4,"2026-08-11",4*10000),
        
        (222,102,14,1,"2026-08-08",1*7000),
        (223,102,14,2,"2026-08-12",2*7000),
        (224,102,15,1,"2026-09-18",1*10000),


        (225,103,11,1,"2026-08-20",1*500),
        (226,103,12,2,"2026-08-26",2*250),
        (227,103,13,1,"2026-08-29",1*8000),
        (228,103,14,1,"2026-09-30",1*7000),
        
        
        (229,104,11,1,"2026-09-12",1*500),
        (230,104,12,2,"2026-09-17",2*250),
        
        
        (231,105,13,2,"2026-08-10",2*8000),
        
        (232,106,14,3,"2026-09-06",3*7000),

    ]

    mycursor.executemany(sql,values)
    mydb.commit()



Create_Database()
Create_Tables()


# Insert_Customer()
# Insert_Product()
# Insert_Orders()



# top 5 customers by spending


def Top_N_Customer_By_Spending(limit_count):
    mycursor.execute("USE Program_25_DB")
    mycursor.execute("select c.customer_id,c.customer_name,SUM(o.Ammount) AS Spending_Ammount FROM orders O INNER JOIN customers C ON O.Customer_id=C.customer_id  GROUP BY customer_id ORDER BY SUM(Ammount) DESC LIMIT %s;",(limit_count,))
    myrecord=mycursor.fetchall()

    print("\n+++++++++++++++++++++++++++++++++")
    print("| Top N Customer By Spending :")
    print("+++++++++++++++++++++++++++++++++")
    for i in myrecord:
        for j in i:
            print("|",j,end="  ")
        print("")
    print("+++++++++++++++++++++++++++++++++\n")



# top 5 products by sales
def Top_N_Product_Sales(limit_count):
    mycursor.execute("USE Program_25_DB")
    mycursor.execute("SELECT O.Product_id,P.Product_name,SUM(O.Quantity) AS Total_Quantity_Count,P.Product_Price*SUM(O.Quantity) AS Total_Quantity_Income FROM orders O INNER JOIN products P ON O.Product_id=P.Product_id  GROUP BY Product_id ORDER BY SUM(Quantity) DESC LIMIT %s",(limit_count,))
    myrecord=mycursor.fetchall()
    print("\n+++++++++++++++++++++++++++++++++")
    print("| Top N Product By Sales :")
    print("+++++++++++++++++++++++++++++++++")
    for i in myrecord:
        for j in i:
            print("| ",j,end=" ")
        print()
    print("+++++++++++++++++++++++++++++++++\n")



# monthly revenue

def Find_Monthly_Revenue():
    mycursor.execute("USE Program_25_DB")
    mycursor.execute("SELECT YEAR(DATE) AS Year,MONTH(DATE) AS MONTHS,SUM(Ammount) AS Total_Revenue FROM orders GROUP BY MONTH(Date) , YEAR(DATE) ORDER BY MONTH(DATE);")
    myrecord=mycursor.fetchall()
    print("\n+++++++++++++++++++++++++++++++++")
    print("| Find Monthly Revenue :")
    print("+++++++++++++++++++++++++++++++++")
    for i in myrecord:
        for j in i:
            print("| ",j,end=" ")
        print()
    print("+++++++++++++++++++++++++++++++++\n")



# customers who never ordered

def Customer_Who_Never_Orderd():
    mycursor.execute("USE Program_25_DB")
    mycursor.execute("SELECT C.Customer_name FROM  customers C  LEFT JOIN orders O ON C.Customer_id=O.Customer_id WHERE O.order_id is NULL;")
    myrecord=mycursor.fetchall()
    print("\n++++++++++++++++++++++++++++++++++++++++")
    print("| Customer Who Never Placed In Orderd :")
    print("++++++++++++++++++++++++++++++++++++++++")
    for i in myrecord:
        for j in i:
            print("| ",j,end=" ")
        print()
    print("++++++++++++++++++++++++++++++++++++++++\n")



# products never purchased
def Product_Never_Purchased():
    mycursor.execute("USE Program_25_DB")
    mycursor.execute("SELECT P.Product_id,P.Product_name FROM products P LEFT JOIN orders O ON P.Product_id=O.Product_id  WHERE O.Product_id is null")
    myrecord=mycursor.fetchall()
    print("\n++++++++++++++++++++++++++++++++++++++++")
    print("| Product Never Purchased :")
    print("++++++++++++++++++++++++++++++++++++++++")
    for i in myrecord:
        for j in i:
            print("| ",j,end=" ")
        print()
    print("++++++++++++++++++++++++++++++++++++++++\n")



# average order value
def Average_Order_Value():
    mycursor.execute("USE Program_25_DB")
    mycursor.execute("SELECT O.Customer_id,C.Customer_name,AVG(O.Ammount) AS Average_Order_Ammount FROM orders O INNER JOIN customers C ON O.Customer_id=C.Customer_id GROUP BY O.customer_id,C.Customer_name ORDER BY AVG(Ammount) DESC")
    myrecord=mycursor.fetchall()
    print("\n++++++++++++++++++++++++++++++++++++++++")
    print("| Customer Average Order Value :")
    print("++++++++++++++++++++++++++++++++++++++++")
    for i in myrecord:
        for j in i:
            print("| ",j,end=" ")
        print()
    print("++++++++++++++++++++++++++++++++++++++++\n")




Top_N_Customer_By_Spending(3)
Top_N_Product_Sales(5)
Find_Monthly_Revenue()
Customer_Who_Never_Orderd()
Product_Never_Purchased()
Average_Order_Value()