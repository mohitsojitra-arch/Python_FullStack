from Packages.Operation_Package.Show_EMI_Detail import Show_EMI_Detail

def Take_Loan(Accounts,User_index,Banks):
    
    if Accounts[User_index].Loan!=0:        
        print("\n--------------------------------------------------------")
        print("| Already Take Loan Not Given Loan in Second Time :    |")
        print("--------------------------------------------------------\n")
    else:

        check_loan=True

        while check_loan:
            try:
                
                print("\n------------------------")
                loan_amt=int(input("| Enter Ammount To Take a Loan : "))
                print("------------------------\n")

                if  loan_amt<=0:
                    print("\n----------------------------------------------")
                    print("| InValid Ammount : Enter Positive Ammount : |")
                    print("----------------------------------------------\n")
                else:

                    if  loan_amt>Banks[0].Bank_Balance:
                        print("\n---------------------------")
                        print(f"| Bank Loan Allowed Under {Banks[0].Bank_Balance}")    
                        print("| Reject Loan Enter Less Amount : ")
                        print("---------------------------\n")
                    else:
                        Accounts[User_index].Loan=loan_amt
                        print("\n------------------------------------")
                        print("| Loan Ammount Is Valid :          |")  
                        print("------------------------------------\n")
                        check_EMI=True

                        while check_EMI:
                            try:
                                print("\n-----------------------")
                                print("| Enter EMI Plan :    |")
                                print("| 1 Year :            |")
                                print("| 2 Year :            |")
                                print("| 3 Year :            |")
                                print("| 4 Year :            |")
                                print("| 5 Year :            |")
                                print("-----------------------\n")
                                EMI_Plan=int(input())

                                if EMI_Plan>5 or EMI_Plan==0:
                                    print("\n-----------------------------")
                                    print("| Not Valid  EMI Option :   |")
                                    print("-----------------------------\n")
                                else:
                                    print("\n------------------------")
                                    print(f"| EMI Plan Set : {EMI_Plan} Year ")
                                    print("| Loan Ammount Store Bank Account  Successfully:")
                                    print("------------------------\n")
                                    check_EMI=False
                                    Accounts[User_index].EMI_Plan_1=EMI_Plan  # years

                                    Accounts[User_index].Account_Balance+=loan_amt

                                    final_Months=EMI_Plan*12    # final Months
                                    final_Ammount=((loan_amt*7)/100)+loan_amt
                                    One_Time_Pay_Money=int(final_Ammount/final_Months)
                                    Accounts[User_index].Loan_id=Banks[0].Loan_Id
                                    Banks[0].Loan_Id+=1
                                    Accounts[User_index].final_Months=final_Months
                                    Accounts[User_index].One_Time_Pay_Money=One_Time_Pay_Money
                                    Accounts[User_index].final_EMI_Ammount=final_Ammount
                                    Accounts[User_index].Reaming_Money=final_Ammount
                                    Accounts[User_index].Reaming_Months=final_Months
                                    Accounts[User_index].Loan_Status=True

                                    
                                    Show_EMI_Detail(Accounts,User_index)
                                    

                            except:
                              print("\n------------------------")
                              print("| Enter Digit Only :   |")
                              print("------------------------\n")

                        check_loan=False


                        
            except:
                print("\n------------------------")
                print("| Enter Digit Only :   |")
                print("------------------------\n")


    
