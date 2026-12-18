# 13. Inheritance + Polymorphism
# Create Payment with CreditCardPayment, UPIPayment, and PayPalPayment. Each implements pay() differently. Call
# pay() without checking the concrete type.


class CreditCardPayment:
    Balance=10000
    def __init__(self):
        print("Enter Ammount To Pay Money : ")
        self.money=int(input())

    def pay(self):
        print("\n--------------------------------")
        self.Balance=self.Balance-self.money
        print("Creadit Card Payment Method : ")
        print("Ammount Pay SuccessFully : ")
        print(f"Final Balance : {self.Balance}")
        print("--------------------------------\n")


class UPIPayment(CreditCardPayment):
    
    def pay(self):
        print("\n--------------------------------")
        self.Balance=self.Balance-self.money
        print("UPI Payment Method : ")
        print("Ammount Pay Successfully : ")
        print(f"Final Balance : {self.Balance}")
        print("--------------------------------\n")


class PayPalPayment(CreditCardPayment):
    def pay(self):
        print("\n--------------------------------")
        self.Balance=self.Balance-self.money
        print("PayPal Payment Method : ")
        print("Ammount Pay Successfully : ")
        print(f"Final Balance : {self.Balance}")
        print("--------------------------------\n")


# Credit=CreditCardPayment()
# Credit.pay()

# UPI1=UPIPayment()
# UPI1.pay()


Paypal1=PayPalPayment()
Paypal1.pay()
