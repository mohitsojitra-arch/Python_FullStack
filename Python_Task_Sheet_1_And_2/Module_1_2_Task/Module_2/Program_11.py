# 11. Magic Methods
# Create a Product class and implement str(), repr(), and eq(). Compare two products and display them
# properly.


class Product:

    def __init__(self,product_id,name,price):
        self.product_id=product_id
        self.name=name
        self.price=price

    def __str__(self):
        return f"product id - {self.product_id} : product name - {self.name} : price - {self.price}"

    def __repr__(self):
        self.price=self.price+1
        return "Product Item is Replced : "

    def __eq__(self,second_obj):
        if not isinstance(second_obj,Product):   # First Parament Compare Object , Second Parament Same Class Object
            return NotImplemented
        else:
            return self.product_id==second_obj.product_id



p1=Product(101,"A1",100)  #__init__ method called
p2=Product(101,"A2",200)
p3=Product(103,"A3",300)


p4=p3

print(p1)   # __str__ Method Called
print(p2)


print(repr(p1))  # __repr__()

print(p1==p2)  # __eq__()

print(p4==p3)