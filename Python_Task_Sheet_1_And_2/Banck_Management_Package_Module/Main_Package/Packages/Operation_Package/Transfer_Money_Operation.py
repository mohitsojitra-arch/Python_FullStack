from Packages.Validation_Package.Ammount_Validation import Ammount_Validation
from Packages.Validation_Package.Account_Balance_Check_Validation import Check_Balance
from datetime import date

def Transfer_Money(Accounts,User_index):

    try:
        check_account=True

        while(check_account):
            try:

                print("\n-------------------------------------") 
                ac_number=int(input("| Enter Account Number To Transfer Money : "))
                print("-------------------------------------\n") 

                if Accounts[User_index].Account_Number==ac_number:
                    print("\n---------------------------------")
                    print("| Not Self Account Transfer :   |")
                    print("---------------------------------\n")
                else:
                    for i in range(0,len(Accounts),1):
                        if Accounts[i].Account_Number==ac_number:           
                            print("\n----------------------------------") 
                            print("| Account Number Is Correct :    |")
                            print("----------------------------------\n")  
                            Receiver_address=i
                            check_account=False
                            break
                    else:
                        print("\n----------------------------------") 
                        print("| Not Valid Account Number :     |")
                        print("----------------------------------\n") 
                        check_account=True
            except:
                print("\n----------------------------")
                print("| Enter Only  Digit!       |")
                print("----------------------------\n")


        check_balancee=True


        while(check_balancee):

            try:
                print("\n------------------------------------------------------------")
                ac_ammount=int(input(f"| Enter Ammount : [Current Balance :  {Accounts[User_index].Account_Balance}] : "))
                print("------------------------------------------------------------\n")

                if Ammount_Validation(ac_ammount)==1:
                        if   Check_Balance(Accounts,User_index,ac_ammount)==True:
                            print("\n-------------------------------------") 
                            print("| Transfer Money Successfullyy : ")
                            check_balancee=False
                            current_amt=Accounts[User_index].Account_Balance
                            Accounts[User_index].Account_Balance-=ac_ammount
                            Accounts[Receiver_address].Account_Balance+=ac_ammount
                            print(f"| Final Balance : {Accounts[User_index].Account_Balance}")
                            print("-------------------------------------\n") 

                            Temp={
                                "Current Balance  ":current_amt,
                                "Receiver Account Number  ":ac_number,
                                "Send  Ammount  ":ac_ammount,
                                "Date : ":date.today(),
                                "Final Balance ":Accounts[User_index].Account_Balance
                            }

                            Accounts[User_index].Transaction_list.append(Temp)

                        else:
                            print("\n----------------------------------------") 
                            print("| Ammount Is High Not Transfer : ")
                            print(f"| Current Balance Is {Accounts[User_index].Account_Balance}")  
                            print("----------------------------------------\n") 
                            check_balancee=True
                else:
                    print("\n----------------------------------------------")
                    print("| InValid Ammount : Enter Positive Ammount : |")
                    print("----------------------------------------------\n")
            except:
                print("\n----------------------------")
                print("| Enter Only Number :      |")
                print("----------------------------\n")
    except:
        print("\n----------------------------")
        print("| Enter Only  Digit!       |")
        print("----------------------------\n")

