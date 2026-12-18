# 19. Factory Method
# Create PaymentFactory that returns the appropriate payment object for card, upi, or paypal.



from abc import ABC,abstractmethod


# Library Class
class Payment(ABC):
    @abstractmethod
    def Pay(self): pass


# Override Method 
class Card(Payment):
    def Pay(self):
        print("Payment Using Card :")


class UPI(Payment):
    def Pay(self):
        print("Payment Using UPI : ")


class Paypal(Payment):
    def Pay(self):
        print("Payment Using Paypal : ")


# Factory Interface 

class PaymentFactory(ABC):
    @abstractmethod
    def CreatePayment(self):
        pass



# Concreate Factory Methods 

class CardFactory(PaymentFactory):
    def CreatePayment(self):
        return Card()


class UPIFactory(PaymentFactory):
    def CreatePayment(self):
        return UPI()


class Paypal(PaymentFactory):
    def CreatePayment(self):
        return Paypal()



# Client Class

class Client():
    def __init__(self,factory:PaymentFactory):
        self.pPayment=factory.CreatePayment()


    def getPayment(self):
        return self.pPayment



def main():
    CardFactory_1=CardFactory()
    CardClinent=Client(CardFactory_1)
    final_cardPayment=CardClinent.getPayment()
    final_cardPayment.Pay()


if __name__=="__main__":
    main()

    