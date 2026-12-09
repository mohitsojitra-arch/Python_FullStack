## W.A.P. that replicates a complete banking system. User should be able to perform below given tasks.

# Open account
# login using account number and password
# logout
# add/withdraw money
# close account
# transfer amount
# keep track of transactions (all)
# maintain total amount of money that bank has
# take loan from bank at 7% interest rate for a time periode and pay EMIs
# Do this without an external database
# Use a JSON file as database
# Use postgresql as database

from Packages.Account_Package.Account_Module import Account
from Packages.Bank_Package.Bank_Module import Bank
from Packages.Validation_Package.User_Login_Validation import Login_Validation
from Packages.Operation_Package.Add_Money_Operation import Add_Money
from Packages.Operation_Package.Withdraw_Money_Operation import Withdraw_Money
from Packages.Operation_Package.Close_Account_Operation import Close_Account
from Packages.Operation_Package.Transfer_Money_Operation import Transfer_Money
from Packages.Operation_Package.Transcation_Record_Operation import Transaction_Record
from Packages.Validation_Package.User_Detail_Validation import Check_User_Name
from Packages.Validation_Package.User_Detail_Validation import Check_User_age
from Packages.Validation_Package.User_Detail_Validation import Check_User_Password


Accounts=[
    Account(101,123,"Mohit Patel",20000,0,0,0,"SBI"),
    Account(102,456,"Raj Patel",15000,0,0,0,"SBI"),
    Account(103,789,"Keval Patel",10000,0,0,0,"SBI"),
]

A1=Account(104,789,"Meet Patel",50000,0,0,0,"SBI")

B1=Bank("SBI","Rajkot-Kalawad Road",1000000,Accounts)



User_input=0
account_num=2501


while(User_input!=9):
    print("\n+++++++++++++++++++++++++\n")
    print("1 For User Login : ")
    print("2 For Create Account : ")
    print("3 For Exit : ")
    print("\n+++++++++++++++++++++++++\n")
    User_input=int(input())

    if User_input==1:
        print("User Login : \n")

        ans=Login_Validation(Accounts)

        User_input2=0

        if ans>=0:
            print("\n--------------------------\n")
            print("Login Successfully : ")
            print("\n--------------------------\n")   

        while(User_input2!=9 and ans>=0):
            print()
            print("\n--------------------------\n")
            print("1 For  Add Money : \n")
            print("2 For Withdrawl Money : \n")
            print("3 For Close Account : \n")
            print("4 For Transfer Amount : \n")
            print("5 For Transaction Recorad Detailed : \n")
            print("6 For Take Loan : \n")
            print("7 For Exit : \n")
            print("\n--------------------------\n")
            User_input2=int(input())

            if User_input2==1:
                print("Add Money : ")
                Add_Money(Accounts,ans)
            elif User_input2==2:
                print("WithDrawl Money :")
                Withdraw_Money(Accounts,ans)
            elif User_input2==3:
                print("Close Account : ")
                Close_Account(Accounts,ans)
                User_input2=9
            elif User_input2==4:
                print("Transfer Ammount :")
                Transfer_Money(Accounts,ans)
            elif User_input2==5:
                print("Transcation Record Detailed :")
                Transaction_Record(Accounts,ans)
            elif User_input2==6:
                print("Take Loan :")

            elif User_input2==7:
                print("Exit : ")
                User_input2=9
            else:
                print("Enter Valid Operation : ")

   
        if ans==-1:
            print("\n--------------------------\n")
            print("UserName and Password Wrong  Try Again : ")
            print("\n--------------------------\n")

    elif User_input==2:
        print("Create Account : ")
        print("\n-------------------------\n")
        ac_name=Check_User_Name()
        ac_age=Check_User_age()
        ac_pass=Check_User_Password()
        Account(103,789,"Keval Patel",10000,0,0,0,"SBI"),
        Accounts.append(Account(account_num,ac_pass,ac_name,0,0,0,0,"SBI"))
        print("Account Created Successfully : ")
        print("Account Detailed : ")
        print(f"Account Number : {account_num}")
        print(f"Account Holder Name : {ac_name}")
        account_num+=1
        print("\n-------------------------\n")
    else:
        print("Exit : ")
        User_input=9
