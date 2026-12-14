from Packages.Operation_Package.Show_EMI_Detail import Show_EMI_Detail
from Packages.Operation_Package.Transcation_Record_Operation import Transaction_Record


def Print_Detail(Accounts,User_index):
    print("\n-------------------------------")
    print("| Show All Detailed :         |")
    print("-------------------------------\n")

    print("\n+++++++++++++++++++++++++++++++++++++")
    print(f"Account Number : {Accounts[User_index].Account_Number}")
    print(f"Account Holder Name : {Accounts[User_index].Account_Name}")
    print(f"Account Balance :  {Accounts[User_index].Account_Balance}")
    print(f"Bank Name :{Accounts[User_index].Bank_Name}")

    Show_EMI_Detail(Accounts,User_index)
    Transaction_Record(Accounts,User_index)
    print("+++++++++++++++++++++++++++++++++++++\n")



