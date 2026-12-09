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
from Packages.Validation_Package.User_Validation import Login_Validation
from Packages.Operation_Package.Account_Operation import Add_Money



Accounts=[
    Account(101,123,"Mohit Patel",20000,0,0,0),
    Account(102,456,"Raj Patel",15000,0,0,0),
    Account(103,789,"Keval Patel",10000,0,0,0),
]


A1=Account(104,789,"Meet Patel",50000,0,0,0)


for i in range(0,len(Accounts),1):
    Accounts[i].Show_Account_Detail()


User_input=0


while(User_input!=9):
    print("\n+++++++++++++++++++++++++\n")
    print("1 For User Login : ")
    print("2 For Exit : ")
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
            elif User_input2==3:
                print("Close Account : ")
            elif User_input2==4:
                print("Transfer Ammount :")
            elif User_input2==5:
                print("Transcation Record Detailed :")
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

    else:
        print("Exit : ")
        User_input=9
