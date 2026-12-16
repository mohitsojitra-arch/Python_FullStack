# Encapsulation & PropertiesCreate a BankAccount class where balance cannot be directly changed to a negative value. Use @property tovalidate it.


class BankAccount:

    def __init__(self,bank_name,bank_address,bank_balance):
        self.bank_name=bank_name
        self.bank_address=bank_address
        self.__bank_balance=bank_balance    # Private Variable Declare 

    def Set_Balance(self,balance):
        if balance>0:
            self.__bank_balance=balance
            print("Balance Set Successfully : ")
        else:
            print("Not Valid Ammount : ")

    def Get_Balance(self):
        print(f"Bank Balance : {self.__bank_balance}")



bank1=BankAccount("SBI","Rajkot",-200000)

bank1.Set_Balance(120000)

bank1.Get_Balance()

# Private Variable Not Access OutSide The Class 
# print(bank1.__bank_balance)  

