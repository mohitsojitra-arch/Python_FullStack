from datetime import date
from Packages.Validation_Package.Account_Balance_Check_Validation import Check_Balance
from Packages.Validation_Package.Ammount_Validation import Ammount_Validation

def Withdraw_Money(Accounts,User_index):

    check_amt=True
    while(check_amt):
            try: 
                print("-------------------------------------------------------------")
                amt=int(input(f"| Enter Withdraw Ammount : [Current Balance {Accounts[User_index].Account_Balance}] : "))
                print("-------------------------------------------------------------")
                print("\n------------------------------------------\n")

                if Ammount_Validation(amt)==1:
                    if Check_Balance(Accounts,User_index,amt)==True:
                        print("\n------------------------------------------")
                        print(f"| WithDraw Ammount Successfullyyy : {amt}")
                        current_amt=Accounts[User_index].Account_Balance
                        Accounts[User_index].Account_Balance-=amt
                        print(f"| Account  Final Ammount : {Accounts[User_index].Account_Balance}")
                        check_amt=False
                        temp={
                            "Status : ":" Debit",
                            "Date : ":date.today(),
                            "Curent Balance : ":current_amt,
                            "Ammount  : ":f" - {amt}",
                            "Final Ammount : ":f"{ Accounts[User_index].Account_Balance}"
                            }
                        Accounts[User_index].Withdraw_Add_list.append(temp)
                        print("------------------------------------------\n")
                    else:
                        print("\n------------------------------------------")
                        print("| Not Valid Balance : Ammount Is High : ")
                        print(f"| Current Balance {Accounts[User_index].Account_Balance}")
                        print("------------------------------------------\n")
                else:
                    print("\n----------------------------------------------")
                    print("| InValid Ammount : Enter Positive Ammount : |")
                    print("----------------------------------------------\n")
            except:
                print("\n----------------------------")
                print("| Enter Only  Digit!       |")
                print("----------------------------\n")



