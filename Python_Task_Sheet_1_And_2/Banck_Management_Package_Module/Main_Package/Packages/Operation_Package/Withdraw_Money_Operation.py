from Packages.Validation_Package.Account_Balance_Check_Validation import Check_Balance
from Packages.Validation_Package.Ammount_Validation import Ammount_Validation

def Withdraw_Money(Accounts,User_index):
    print("Enter Withdraw Ammount : ")
    amt=int(input())
    print("\n------------------------------------------\n")

    if Ammount_Validation(amt)==1:
        if Check_Balance(Accounts,User_index,amt)==True:
            print("\n------------------------------------------\n")
            print(f"WithDraw Ammount Successfullyyy : {amt}")
            Accounts[User_index].Account_Balance-=amt
            print(f"Account  Final Ammount : {Accounts[User_index].Account_Balance}")
            print("\n------------------------------------------\n")
        else:
            print("Not Valid Balance : Ammount Is High : ")
            print(f"Current Balance {Accounts[User_index].Account_Balance}")
    else:
        print("InValid Ammount : ")



