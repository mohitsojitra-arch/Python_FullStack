# 23. Dependency Injection
# Create OrderService that receives Repository, PaymentService, and NotificationService through its constructor
# instead of creating them internally.


from abc import ABC,abstractmethod


class Repository:
    def Order_Save(self):
        print("Order Save Successfully :")



# ------------------------------------

class PaymentServices(ABC):
    @abstractmethod
    def Pay(self,Money):
        pass


class Card_Payment(PaymentServices):

    def __init__(self):
        self.Payment_Type="Card Payment :"

    def Pay(self,Money):
        print(f"Order Payment Successfully Done ! {Money}")

class UPI_Payment(PaymentServices):
    def __init__(self):
        self.Payment_Type="UPI Payment :"

    def Pay(self,Money):
        print(f"Order Payment Successfully Done ! {Money}")
        

class GooglePay_Payment(PaymentServices):
    def __init__(self):
        self.Payment_Type="GooglePay Payment :"

    def Pay(self,Money):
        print(f"Order Payment Successfully Done ! {Money}")
    
class PhonePay_Payment(PaymentServices):
    def __init__(self):
        self.Payment_Type="PhonePay Payment :"

    def Pay(self,Money):
        print(f"Order Payment Successfully Done ! {Money}")
        


# ------------------------------------

class NotificationServices(ABC):
    @abstractmethod
    def Send_Notification(self):
        pass


class Whatsapp_Notification(NotificationServices):
    def Send_Notification(self):
        print("Notification Send In Register Whatsapp Number  : ")


class Email_Notification(NotificationServices):
    def Send_Notification(self):
        print("Notification Send In Register Email Address : ")


class Messanger_Notification(NotificationServices):
    def Send_Notification(self):
        print("Notification Send In Register Mobile Number : ")


# ------------------------------------


class Order_Detail:
    def __init__(self,Order_id,Customer_id,Product_id,Product_Name,Product_Quantity,Product_Ammount):
        self.Order_id=Order_id
        self.Customer_id=Customer_id
        self.Product_id=Product_id
        self.Product_Name=Product_Name
        self.Product_Quantity=Product_Quantity
        self.Product_Ammount=Product_Ammount


    def Print_Order_Detail(self):
            print(f"Order Id : {self.Order_id}")
            print(f"Customer Id : {self.Customer_id}")
            print(f"Product Id {self.Product_id}")
            print(f"Product Name : {self.Product_Name}")
            print(f"Product Quantity : {self.Product_Quantity}")
            print(f"Product Ammount : {self.Product_Ammount}")
            

# ------------------------------------


class OrderService:
    def __init__(self,Order_Detail,Repository,PaymentServices,NotificationServices):
        self.Order_Detail=Order_Detail
        self.Repository=Repository
        self.PaymentService=PaymentServices
        self.NotificationServices=NotificationServices

    def Place_Order(self):
        print("\n------------------------------------------")
        self.Order_Detail.Print_Order_Detail()
        print("------------------------------------------")
        self.PaymentService.Pay(self.Order_Detail.Product_Ammount*self.Order_Detail.Product_Quantity)
        print(f"Payment Type : {self.PaymentService.Payment_Type}")
        print("------------------------------------------")
        self.NotificationServices.Send_Notification()
        print("------------------------------------------")
        self.Repository.Order_Save()
        print("------------------------------------------\n")

       

# ------------------------------------


Order1=Order_Detail(101,201,301,"Mouse",2,350)
R1=Repository()
GP=GooglePay_Payment()
EN=Email_Notification()


Order_Services1=OrderService(Order1,R1,GP,EN)
Order_Services1.Place_Order()