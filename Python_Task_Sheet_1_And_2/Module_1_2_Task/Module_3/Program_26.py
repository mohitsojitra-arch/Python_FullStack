# 26. SQL Optimization
# Take a slow query involving customers, orders, order_items, and products. Use EXPLAIN/EXPLAIN ANALYZE and add
# appropriate indexes. Explain why each index helps.



import mysql.connector


mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="mohit@2005"
)


mycursor=mydb.cursor()


def Create_Database():
    mycursor.execute("CREATE DATABASE IF NOT EXISTS Program_26_DB")



def Create_Tables():
    mycursor.execute("USE Program_26_DB")
    mycursor.execute("CREATE TABLE IF NOT EXISTS Customers (Customer_id INT AUTO_INCREMENT PRIMARY KEY,Customer_name VARCHAR(250),Customer_email VARCHAR(250))")

    mydb.commit()

    mycursor.execute("CREATE TABLE IF NOT EXISTS Products (Product_id INT AUTO_INCREMENT PRIMARY KEY, Product_name VARCHAR(250) , Product_price VARCHAR(250),Product_Quantity INT)")

    mydb.commit()


    mycursor.execute("CREATE TABLE IF NOT EXISTS Orders (Order_id INT AUTO_INCREMENT PRIMARY KEY , Customer_id INT,Product_id INT,Quantity INT,Date DATE, Ammount INT,FOREIGN KEY (Customer_id) REFERENCES Customers(Customer_id), FOREIGN KEY (Product_id) REFERENCES Products(Product_id))")

    mydb.commit()




def Insert_Customer():
    mycursor.execute("USE Program_26_DB")
    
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
    mycursor.execute("USE Program_26_DB")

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
    mycursor.execute("USE Program_26_DB")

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



# Create_Database()
# Create_Tables()


# Insert_Customer()
# Insert_Product()
# Insert_Orders()



def Explain_and_ExplainAnalyzer():
    mycursor.execute("USE Program_26_DB")
    mycursor.execute("EXPLAIN SELECT * FROM orders;")
    myrecord=mycursor.fetchall()

    print("\n----------------------------------------------------")
    print("Orders Table EXPLAIN : ")
    print("----------------------------------------------------")
    print(myrecord)
    print("----------------------------------------------------\n")

    mycursor.execute("EXPLAIN SELECT * FROM customers;")
    myrecord=mycursor.fetchall()

    print("\n----------------------------------------------------")
    print("Customer Table EXPLAIN : ")
    print("----------------------------------------------------")
    print(myrecord)
    print("----------------------------------------------------\n")


    mycursor.execute("EXPLAIN SELECT * FROM orders WHERE Order_id=220;")
    myrecord=mycursor.fetchall()

    print("\n----------------------------------------------------")
    print("Orders Table EXPLAIN  With Where Condition: ")
    print("----------------------------------------------------")
    print(myrecord)
    print("----------------------------------------------------\n")

    mycursor.execute("EXPLAIN SELECT * FROM Customers WHERE customer_id=106;")
    myrecord=mycursor.fetchall()

    print("\n----------------------------------------------------")
    print("Customer Table EXPLAIN  With Where Condition: ")
    print("----------------------------------------------------")
    print(myrecord)
    print("----------------------------------------------------\n")

    mycursor.execute("EXPLAIN ANALYZE SELECT * FROM Customers WHERE customer_id=106;")
    myrecord=mycursor.fetchall()

    print("\n----------------------------------------------------")
    print("Customer Table EXPLAIN  Analyze With Where Condition: ")
    print("----------------------------------------------------")
    print(myrecord)
    print("----------------------------------------------------\n")


    mycursor.execute("EXPLAIN ANALYZE SELECT * FROM orders WHERE Order_id=220;")
    myrecord=mycursor.fetchall()

    print("\n----------------------------------------------------")
    print("Orders Table EXPLAIN  Analyze With Where Condition: ")
    print("----------------------------------------------------")
    print(myrecord)
    print("----------------------------------------------------\n")






def Create_Index():
    mycursor.execute("USE Program_26_DB")
    mycursor.execute("CREATE INDEX Email_index ON Customers(Customer_email);")
    mydb.commit()


def Drop_Index():
    mycursor.execute("USE Program_26_DB")
    mycursor.execute("ALTER TABLE Customers DROP INDEX Email_index")
    mydb.commit()

    


Explain_and_ExplainAnalyzer()


Create_Index()
Drop_Index()







