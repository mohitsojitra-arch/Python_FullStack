class Bank:
    Bank_Balance=100000
    

class Account(Bank):


    def __init__(self,Account_Number,Account_Password,Account_Name,Account_Balance,Account_Transfer_Money,Account_Withdraw_Money,Account_Add_Money):
        self.Account_Number=Account_Number
        self.Account_Password=Account_Password
        self.Account_Name=Account_Name
        self.Account_Balance=Account_Balance
        self.Account_Transfer_Money=Account_Transfer_Money
        self.Account_Withdraw_Money=Account_Withdraw_Money
        self.Account_Add_Money=Account_Add_Money
        self.Transaction_list=list()

    def Show_Account_Detail(self):
        print("\n-----------------------------\n")
        print(f"Account  Number : {self.Account_Number}")
        print(f"Account  Password : {self.Account_Password}")
        print(f"Account  Name : {self.Account_Name}")
        print(f"Account  Balance : {self.Account_Balance}")
        print(f"Account  Transfer Money  : {self.Account_Transfer_Money}")
        print(f"Account  Withdraw Money  : {self.Account_Withdraw_Money}")
        print("\n-----------------------------\n")



    def Add_Money(self,user_index,Accounts):
        print("Enter Amount : ")
        amount=int(input())
        Accounts[user_index].Account_Balance+=amount
        print("\n----------------------------\n")
        print(f"Final Balance : {Accounts[user_index].Account_Balance}")
        print("\n----------------------------\n")
        

    def Withdraw(self,user_index,Accounts):
        print("Enter Money : ")
        amount=int(input())
        if  amount>Accounts[user_index].Account_Balance:
            print("\n-----------------------\n")
            print(f"Amount Is High : {amount}")
            print(f"Not Withdraw :")
            print("\n-----------------------\n")
        else:
            print("\n-----------------------\n")
            print(f"Withdrawl Money Successfully : {amount}")
            Accounts[user_index].Account_Balance-=amount
            print(f"Final Balance : {Accounts[user_index].Account_Balance}")
            print("\n-----------------------\n")

    
    def Close_Account(self):
       print("\n-------------------------\n")
       print("Account Close Permenently : ")
       print("\n-------------------------\n")

    
    def Transfer_Money(self,Accounts,user_index):

        print("Enter  Recever Account Number : ")
        recever_account_number=int(input())

        print("Enter Ammount To Send : ")
        ammount=int(input())

        for i in range(0,len(Accounts),1):
            if Accounts[i].Account_Number==recever_account_number:
                recever_index=i
                break
        
        if ammount>Accounts[user_index].Account_Balance:
            print("\n--------------------------------------\n")
            print("High Ammount :")
            print(f"Current Balance {Accounts[user_index].Account_Balance}")
            print("Transaction Failed : ")
            print("\n--------------------------------------\n")
        else:
            Accounts[user_index].Account_Balance-=ammount
            Accounts[recever_index].Account_Balance+=ammount
            print("\n--------------------------------------\n")
            print("Transaction Compelete Successfullyy :")
            print(f"Final Balance {Accounts[user_index].Account_Balance}")
            print("\n--------------------------------------\n")

            obj={
                "Recever Name  ":Accounts[recever_index].Account_Name,
                "Recever Account Number":recever_account_number,
                "Send Ammount":ammount,
            }

            self.Transaction_list.append(obj)

            print(self.Transaction_list)


    def Transaction_Record(self):

        for i in self.Transaction_list:
            for k,v in i.items():
                print(f"{k} -> {v}") 
                print("\n---------------------------------------\n")


    def Take_loan(self):
        print("Enter Ammount To Take Loan : ")
        self.loan_ammount=int(input())


        if self.loan_ammount<=super().Bank_Balance:
            Bank.Bank_Balance-=self.loan_ammount
            print("Loan Successfully Withdrawl : ")

            print("Enter EMI Duration ")
            print("\n---------------------\n")
            print("12 Months :")
            print("15 Months :")
            print("16 Months :")
            print("\n---------------------\n")
            self.EMI_duration=int(input())

            p=self.loan_ammount
            n=self.EMI_duration
            r=7

            interest_ammount=((p*7)/100)
            self.final_EMI_ammount=interest_ammount+self.loan_ammount

            self.Paid_EMI=0
            self.Remaining_group=self.EMI_duration
            self.One_Time_Pay_Ammount=int(self.final_EMI_ammount/self.EMI_duration)


        else:
            print("Loan Ammount High : ")
            

    def Check_Loan_Detail(self):
        print("\n----------------------------------\n")
        print(f"Loan Total Ammount {self.loan_ammount}")    
        print(f"EMI Duration Months : {self.EMI_duration}")
        print(f"EMI + Interest Value {self.final_EMI_ammount}")
        print(f"One Time Paid Ammount {self.One_Time_Pay_Ammount}")
        print(f"EMI Remaining Months {self.Remaining_group}")
        print(f"EMI Pendding Ammount {self.final_EMI_ammount-self.Paid_EMI}")
        print(f"Total  Paid EMI : {self.Paid_EMI}")
        print("\n----------------------------------\n")


    def Pay_EMI(self,user_index,Accounts):
        print("Pay EMI : ")
        
        if  self.One_Time_Pay_Ammount<=Accounts[user_index].Account_Balance:
            Accounts[user_index].Account_Balance-=self.One_Time_Pay_Ammount
            self.Paid_EMI+=self.One_Time_Pay_Ammount
            self.Remaining_group-=1
        else:
            print("Account Not Valid Balance : ")







                        

