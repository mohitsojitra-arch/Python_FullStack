# 22. Strategy Pattern + Polymorphism
# Create DiscountStrategy with NoDiscount, PercentageDiscount, and FixedDiscount. Let an order use any strategy
# without changing its own code.



from abc import ABC,abstractmethod



class DiscountStrategy(ABC):
    @abstractmethod
    def Calculate_Discount(self,Ammount):
        pass



class NoDiscount(DiscountStrategy):

    def __init__(self):
        self.Discount_Type="No Discount  "
        
    def Calculate_Discount(self,Ammount,Quantity):
        return Ammount*Quantity


class PercentageDiscount(DiscountStrategy):

    def __init__(self,Discount_Percentage):
        self.Discount_Percentage=Discount_Percentage
        self.Discount_Type=f"Percentage Discount  {self.Discount_Percentage}"

    def Calculate_Discount(self,Ammount,Quantity):
        return (Ammount*Quantity)-(((Ammount*Quantity)*self.Discount_Percentage)/100)


class FixedDiscount(DiscountStrategy):

    def __init__(self,Discount_Money):
        self.Discount_Money=Discount_Money
        self.Discount_Type=f"Fixed Discount  {self.Discount_Money}"

    def Calculate_Discount(self,Ammount,Quantity):
        return (Ammount*Quantity)-self.Discount_Money


class Orders:
    def __init__(self,Order_id,Customer_id,Product_id,Product_name,Ammount,Quantity,DiscountStrategy):
        self.Order_id=Order_id
        self.Customer_id=Customer_id
        self.Product_id=Product_id
        self.Product_name=Product_name
        self.Quantity=Quantity
        self.DiscountStrategy=DiscountStrategy
        self.Ammount=Ammount



    def Print_Discount_Detail(self):
            print("\n------------------------------")
            print(f"Order Id : {self.Order_id}")
            print(f"Customer Id : {self.Customer_id}")
            print(f"Product  Id : {self.Product_id}")
            print(f"Product  Name : {self.Product_name}")
            print(f"Product  Ammount : {self.Ammount}")
            print(f"Product  Quantity : {self.Quantity}")
            print(f"Discount Type : {self.DiscountStrategy.Discount_Type}")
            print(f"After Discount Ammount : {self.DiscountStrategy.Calculate_Discount(self.Ammount,self.Quantity)}")
            print("------------------------------\n")



N1=NoDiscount()
P1=PercentageDiscount(10)
F1=FixedDiscount(1200)



Order1=Orders(101,201,1,"Mouse",210,2,N1)
Order1.Print_Discount_Detail()



Order2=Orders(102,202,2,"KeyWord",500,3,P1)
Order2.Print_Discount_Detail()


Order3=Orders(103,203,3,"Monitor",9000,1,F1)
Order3.Print_Discount_Detail()