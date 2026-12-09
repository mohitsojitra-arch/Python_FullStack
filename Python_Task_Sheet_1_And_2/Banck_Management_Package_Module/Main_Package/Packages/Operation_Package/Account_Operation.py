from Packages.Validation_Package.User_Validation import Ammount_Validation


def Add_Money(Accounts,User_index):
    print("\n-----------------------\n")
    print("Enter Ammount : ")
    print("\n-----------------------\n")
    amt=int(input())

    if Ammount_Validation(amt)==1:
        Accounts[User_index].Account_Balance+=amt
        print(f"Ammount Successfully Add : {amt}")
    else:
        print("InValid Valid Ammount : ")
