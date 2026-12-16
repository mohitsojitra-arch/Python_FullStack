-- Create Table

create table products(
product_id int,
product_name varchar(250),
product_quantity int,
product_price int
)


-- Inster Data

insert into products values 
(101,'Book',12,10),
(102,'Pen',8,5),
(103,'xyz',5,15),
(105,'ABC',4,20)


-- Select Data

select * from products


-- Update Data

update products set product_name='mouse' where product_id=103


-- Delete Data

delete from products where product_id=105
