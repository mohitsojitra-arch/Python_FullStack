from Packages.Operation_Package.Show_EMI_Detail import Show_EMI_Detail

def Pay_EMI(Accounts,User_index):

    if not Accounts[User_index].Loan_Status:
        print("\n---------------------------------------------")
        print("| Not Pay EMI You Are Not Take a Loan :     |")
        print("---------------------------------------------\n")
        return

    if Accounts[User_index].Reaming_Money<=0:
       print("\n-------------------------------------------")
       print("| EMI Compeletelyy : Not Need To Pay      |")
       print("-------------------------------------------\n")
    else:
        if Accounts[User_index].One_Time_Pay_Money>Accounts[User_index].Account_Balance:
            print("\n-------------------------------------------------------------------------------")
            print(f"| Balance Not Present : Current Account Balance {Accounts[User_index].Account_Balance}")
            print("-------------------------------------------------------------------------------\n")
        else:
            

            check_emi=True

            while   check_emi:

                try:
                    print("\n------------------")
                    print("| EMI Pay        |")
                    print("| 1 For Yes :    |")
                    print("| 2 For No       |")
                    print("------------------\n")
                    emi_opt=int(input())

                    if emi_opt==1:
                        print("\n-------------------------------")
                        print("| EMI Paid Successfully :     |")
                        print("-------------------------------\n")

                        Accounts[User_index].Reaming_Months-=1
                        Accounts[User_index].Reaming_Money=Accounts[User_index].Reaming_Money-Accounts[User_index].One_Time_Pay_Money

                        Show_EMI_Detail(Accounts,User_index)

                        check_emi=False
                    elif emi_opt==2:
                        print("\n-------------------------")
                        print("| EMI Not Paid :        |")
                        print("-------------------------\n")
                        check_emi=False
                    else:
                            print("\n-------------------------------")
                            print("| Enter Valid Option :        |")
                            print("-------------------------------\n")
                except:
                    print("\n-------------------------------")
                    print("| Enter Digit Only :          |")
                    print("-------------------------------\n")