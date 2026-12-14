from Packages.Validation_Package.Ammount_Validation import Ammount_Validation
from datetime import date

def Add_Money(Accounts,User_index):

    check_amt=True

    while check_amt:
        try:
            print("\n------------------------------------------")
            print("| Enter Ammount  To Add Money :          |")
            print("------------------------------------------")
            amt=int(input())

            if Ammount_Validation(amt)==1:
                current_amt=Accounts[User_index].Account_Balance
                Accounts[User_index].Account_Balance+=amt
                check_amt=False
                
                print("------------------------------------------")
                print(f"Ammount Successfully Add : {amt}")
                print("------------------------------------------")
                temp={
                    "Status : ":"  Credit",
                    "Date : ":date.today(),
                    "Current Balance ":current_amt,
                    "Ammount  : ":f" + {amt}",
                    "Final Ammount : ":f"= {Accounts[User_index].Account_Balance}"
                }
                Accounts[User_index].Withdraw_Add_list.append(temp)
            else:
                print("\n-----------------------------------------------")
                print("| InValid  Ammount Enter Positive Ammount  :  |")
                print("-----------------------------------------------")

        except:            
            print("---------------------------------")
            print("| Enter Number Ammount Only :   |")
            print("---------------------------------\n")
       