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


