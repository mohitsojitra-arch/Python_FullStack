# Data ClassesConvert a normal Product class into a Python @dataclass with name, price, and quantity.


from dataclasses import dataclass


@dataclass
class product:
    name:str
    price:float
    quantity:int = 0



pro1=product(name="Books",price=30.6,quantity=12)

print(pro1)
print(f"Product Name : {pro1.name}")
print(f"Product Price : {pro1.price}")
print(f"Product Quntity : {pro1.quantity}")