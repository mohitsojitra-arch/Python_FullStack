import mysql.connector


mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="mohit@2005"
)

print(mydb)


mycursor=mydb.cursor()

# Create Database
mycursor.execute("CREATE DATABASE demo2")

# Show DataBase
mycursor.execute("SHOW DATABASES")
for x in mycursor:
  print(x)


# Switch Database


# Create Table Product
mycursor.execute("CREATE TABLE PRODUCTS  (Id INT AUTO_INCREMENT PRIMARY KEY , Product_name VARCHAR(255),Quantity INT DEFAULT 0,Price DECIMAL(10,2) NOT NULL,Is_available BOOLEAN DEFAULT TRUE)")


# Insert Data
mycursor.execute("USE demo2")
sql="INSERT INTO PRODUCTS (Product_name,Quantity,Price,Is_available) VALUES (%s,%s,%s,%s)"
val=("Book",12,30,True)
mycursor.execute(sql,val)
mydb.commit()


# Insert Multiple Record 
mycursor.execute("USE demo2")
sql="INSERT INTO PRODUCTS (Product_name,Quantity,Price,Is_available) VALUES (%s,%s,%s,%s)"

val=[
    ("A1",8,10,False),
    ("B1",1,8,False),
    ("C1",3,12,True),
    ("D1",9,19,False),
    ("A2",12,30,True),
    ("B2",12,30,True)
]

mycursor.executemany(sql,val)
mydb.commit()


# SELECT Data
mycursor.execute("USE demo2")
mycursor.execute("SELECT * FROM PRODUCTS")
myresult=mycursor.fetchall()

for i in myresult:
    print(i)


# Update Data
mycursor.execute("USE demo2")
mycursor.execute("UPDATE PRODUCTS SET Product_name='XYZ' where Id=1")
mydb.commit()


# Delete Data
mycursor.execute("USE demo2")
mycursor.execute("DELETE FROM PRODUCTS WHERE Product_name='A2'")
mydb.commit()




