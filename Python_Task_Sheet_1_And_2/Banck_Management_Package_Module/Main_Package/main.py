# ## W.A.P. that replicates a complete banking system. User should be able to perform below given tasks.

# # Open account
# # login using account number and password
# # logout
# # add/withdraw money
# # close account
# # transfer amount
# # keep track of transactions (all)
# # maintain total amount of money that bank has
# # take loan from bank at 7% interest rate for a time periode and pay EMIs
# # Do this without an external database
# # Use a JSON file as database
# # Use postgresql as database    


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
from Packages.Operation_Package.Show_Account_Detail import Show_Account_Detail
from Packages.Operation_Package.Take_A_Loan_Operation import Take_Loan
from Packages.Operation_Package.Show_EMI_Detail import Show_EMI_Detail
from Packages.Operation_Package.Pay_EMI_Operation import Pay_EMI
from Packages.Operation_Package.Print_All_Detail import Print_Detail

Accounts = [
    Account(2500, "Mohit@2005", "Mohit Patel", 20000, 0, 0, 0, "SBI"),
    Account(2499, "Rohit@2005", "Rohit Patel", 15000, 0, 0, 0, "SBI"),
]

Banks = [
    Bank("SBI", "Rajkot-Kalawad Road", 1000000, Accounts)
]

User_input = 0
account_num = 2501


while User_input != 3:

    Valid_input = True

    while Valid_input:
        print()
        print("+++++++++++++++++++++++++")
        print("+                       +")
        print("+ 1 For User Login      +")
        print("+                       +")
        print("+ 2 For Create Account  +")
        print("+                       +")
        print("+ 3 For Exit            +")
        print("+                       +")
        print("+++++++++++++++++++++++++")

        try:
            print()
            User_input = int(input("Enter Your Choice: "))

            if User_input in [1, 2, 3]:
                Valid_input = False
            else:
                print("\n----------------------------")
                print("| Enter Valid Digit!       |")
                print("----------------------------\n")
                

        except ValueError:
            print("Enter Digit Only!")

    if User_input == 1:
        print()
        print("----------------------------")
        print("| User Login:              |")
        print("----------------------------")
        print()

        ans = Login_Validation(Accounts)

        User_input2 = 0

        if ans >= 0:
            print("\n--------------------------")
            print("| Login Successfully!    |")
            print("--------------------------")
            while User_input2 != 7 and User_input2 != 9:

                Valid_input2 = True

                while Valid_input2:

                    print("\n-----------------------------")
                    print("| 1 For Add Money           |")
                    print("| 2 For Withdraw Money      |")
                    print("| 3 For Close Account       |")
                    print("| 4 For Transfer Amount     |")
                    print("| 5 For Transaction Record  |")
                    print("| 6 For Loan                |")
                    print("| 7 For Logout              |")
                    print("| 8 For Show Account Detail |")
                    print("-----------------------------")

                    try:
                        User_input2 = int(input("Enter Your Choice: "))

                        if User_input2 >= 1 and User_input2 <= 8:
                            Valid_input2 = False
                        else:
                            print("\n----------------------------")
                            print("| Enter Valid Digit!       |")
                            print("----------------------------\n")

                    except ValueError:
                        print("\n----------------------------")
                        print("| Enter Only Number :      |")
                        print("----------------------------\n")


                # Operations

                if User_input2 == 1:
                    Add_Money(Accounts, ans)
                    Print_Detail(Accounts,ans)

                elif User_input2 == 2:
                    Withdraw_Money(Accounts, ans)
                    Print_Detail(Accounts,ans)

                elif User_input2 == 3:
                    Close_Account(Accounts, ans)
                    Print_Detail(Accounts,ans)
                    User_input2 = 9

                elif User_input2 == 4:
                    Transfer_Money(Accounts, ans)
                    Print_Detail(Accounts,ans)

                elif User_input2 == 5:
                    Transaction_Record(Accounts, ans)
                    Print_Detail(Accounts,ans)

                elif User_input2 == 6:

                    User_input3 = 0

                    while User_input3 != 4:

                        print("\n------------------------------------")
                        print("| 1 For Take a Loan                |")
                        print("| 2 For Pay EMI                    |")
                        print("| 3 For Show Loan + EMI Detail     |")
                        print("| 4 For Exit                       |")
                        print("------------------------------------\n")

                        try:
                            print("------------------------------------\n")
                            User_input3 = int(input("| Enter Your Choice: "))
                            print("\n------------------------------------")

                            if User_input3 == 1:
                                Take_Loan(Accounts, ans, Banks)

                            elif User_input3 == 2:
                                Pay_EMI(Accounts, ans)

                            elif User_input3 == 3:
                                Show_EMI_Detail(Accounts, ans)

                            elif User_input3 == 4:
                                print("\n--------------------------")
                                print("| Exit Loan Menu :       |")
                                print("--------------------------\n")

                            else:
                                print("\n-------------------------------")
                                print("| Enter Valid Option :        |")
                                print("-------------------------------\n")

                        except ValueError:
                            print("\n-------------------------------")
                            print("| Enter Digit Only :          |")
                            print("-------------------------------\n")

                elif User_input2 == 7:
                    print("\n-------------------------------")
                    print("| Logout Successfully!        |")
                    print("-------------------------------\n")

                elif User_input2 == 8:
                    print("\n-------------------------------")
                    print("| Show Account Detail :       |")
                    print("-------------------------------\n")
                    Show_Account_Detail(Accounts, ans)
                    

        else:
            print("\n---------------------------------------------")
            print("| Username and Password Wrong! Try Again.   |")
            print("---------------------------------------------\n")

    elif User_input == 2:


        print("\n-------------------------")
        print("| Create Account:       |")
        print("-------------------------\n")


        ac_name = Check_User_Name()
        ac_age = Check_User_age()
        ac_pass = Check_User_Password()

        Accounts.append(
            Account(account_num, ac_pass, ac_name, 0, 0, 0, 0, "SBI")
        )

        print("\n------------------------------------")
        print("| Account Created Successfully!")
        print("| Account Details:")
        print(f"| Account Number: {account_num}")
        print(f"| Account Holder Name: {ac_name}")
        print("------------------------------------\n")

        account_num += 1

        print("-------------------------")

    elif User_input == 3:
        print("\n-------------------------------------------")
        print("| Thank You For Using  Banking System!    |")
        print("-------------------------------------------\n")



