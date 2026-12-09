from Packages.Validation_Package.Ammount_Validation import Ammount_Validation
from Packages.Validation_Package.Account_Balance_Check_Validation import Check_Balance

def Transfer_Money(Accounts,User_index):
    print("Enter Account Number To Transfer Money : ")
    ac_number=int(input())

    print("Enter Ammount :")
    ac_ammount=int(input())

    print("\n-------------------------------------\n") 
    if Ammount_Validation(ac_ammount)==1:
            if   Check_Balance(Accounts,User_index,ac_ammount)==True:
                print("Transfer Money Successfullyy : ")
                Accounts[User_index].Account_Balance-=ac_ammount
                print(f"Final Balance : {Accounts[User_index].Account_Balance}")

                Temp={
                    "Receiver_Account_Number":ac_number,
                    "Ammount ":ac_ammount,
                    "Final Balance ":Accounts[User_index].Account_Balance
                }

                Accounts[User_index].Transaction_list.append(Temp)

            else:
                print("Ammount Is High Not Transfer : ")
                print(f"Current Balance Is {Accounts[User_index].Account_Balance}")  
    else:
        print("Enter Valid Ammount : ")
    print("\n-------------------------------------\n") 

