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



from Account_Module import Account
from Account_Module import Bank


Accounts=[
    Account(101,123,"Mohit Patel",20000,0,0,0),
    Account(102,456,"Raj Patel",15000,0,0,0),
    Account(103,789,"Keval Patel",10000,0,0,0),
]


A1=Account(104,789,"Meet Patel",50000,0,0,0)

# for i in range(0,len(Accounts),1):
#     Accounts[i].Show_Account_Detail()

exit=10
userfound=False
close_account=False

while (exit!=9):

    print("\n++++++++++++++++++++++++++++++++++++++\n")
    print("1 For Longin Account : \n")
    print("2 For Exit : ")
    print("\n++++++++++++++++++++++++++++++++++++++\n")
    print("\n Choose Option : \n")
    User=int(input())
    print("\n++++++++++++++++++++++++++++++++++++++\n")

    close_account=False
    userfound=False

    if User==1:
        print("User Login : ")
        print("\n++++++++++++++++++++++++++++++++++++++\n")
        print("Enter Account Number : ")
        User_ac=int(input())
        print("Enter Password :")
        User_ps=int(input())
        print("\n++++++++++++++++++++++++++++++++++++++\n")

        for i in range(0,len(Accounts),1):
            if Accounts[i].Account_Number==User_ac and Accounts[i].Account_Password==User_ps:
                print("Login Successfull : ")
                userfound=True
                user_index=i


                while(exit!=8):
                    print("\n++++++++++++++++++++++++++++++++++++++\n")
                    print("1 For Logout Account : \n")
                    print("2 For Add  Money : \n")
                    print("3 For Withdraw  Money : \n")
                    print("4 For Close Account : \n")
                    print("5 For Transfer Money : \n")
                    print("6 For Transcation Recored : \n")
                    print("7 For Take Loan: \n")
                    print("8 For Exit : ")
                    print("\n++++++++++++++++++++++++++++++++++++++\n")
                    print("\n Choose Option : \n")
                    User=int(input())
                    print("\n++++++++++++++++++++++++++++++++++++++\n")       

                    if User==1:
                        print("LogOut User : ") 
                        exit=8 
                    elif User==2:
                        print("Add Money : ")
                        A1.Add_Money(user_index,Accounts)
                    elif User==3:
                        print("Withdraw Money :")
                        A1.Withdraw(user_index,Accounts)
                    elif User==4:
                        print("Close Account :")
                        close_account=True
                        A1.Close_Account()
                        exit=8
                    elif User==5:
                        print("Transfer Money : ")
                        A1.Transfer_Money(Accounts,user_index)
                    elif User==6:
                        print("Transcation Recorad :")
                        A1.Transaction_Record()
                    elif User==7:   
                        loan_user=0

                        while(loan_user!=4):
                            print("\n----------------------\n")
                            print("Loan Department :\n")
                            print("1 For Take Loan :\n")
                            print("2 For Loan Status : \n")
                            print("3 For Pay Loan EMI : \n")
                            print("4 For Exit : ")
                            print("\n----------------------\n")
                            loan_user=int(input())

                            if loan_user==1:
                                print("Take Loan : ")
                                A1.Take_loan()
                            elif loan_user==2:
                                print("Loan Status : ")
                                A1.Check_Loan_Detail()
                            elif loan_user==3:
                                print("Pay Loan EMI : ")
                                A1.Pay_EMI(user_index,Accounts)
                            elif loan_user==4:
                                print("Exit")
                                loan_user=4
                            else:
                                print("Enter Valid Option : ")
                    elif User==8:
                        print("Exit")
                        break
                    else:
                        print("Enter Valid Option : ")   

        if userfound==False: 
             print("Wrong Account Number and Password : ")    

        if close_account:
            Accounts.pop(user_index)  
            close_account=False


    elif User==2:
        exit=9
    else:
        print("Choose Valid option :")
  



