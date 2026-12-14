def Show_Account_Detail(Accounts,User_index):
        print("\n----------------------------")
        print(f"| Account User Name : {Accounts[User_index].Account_Name}")
        print(f"| Account Total Balance :{Accounts[User_index].Account_Balance}")
        print(f"| Account Number : {Accounts[User_index].Account_Number}")
        if Accounts[User_index].Loan_Status:
                print(f"| Account Loan :{Accounts[User_index].Loan_id}")
                print(f"| Account Loan :{Accounts[User_index].Loan}")
        print("----------------------------\n")
