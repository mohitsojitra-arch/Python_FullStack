class Account:
    def __init__(self,Account_Number,Account_Password,Account_Name,Account_Balance,Account_Transfer_Money,Account_Withdraw_Money,Account_Add_Money,Bank_Name):
        self.Account_Number=Account_Number
        self.Account_Password=Account_Password
        self.Account_Name=Account_Name
        self.Account_Balance=Account_Balance
        self.Account_Transfer_Money=Account_Transfer_Money
        self.Account_Withdraw_Money=Account_Withdraw_Money
        self.Account_Add_Money=Account_Add_Money
        self.Bank_Name=Bank_Name
        self.Transaction_list=list()   # 
        self.Withdraw_Add_list=list()
        self.Loan=0
        self.EMI_Plan_1=0
        self.final_Months=0
        self.One_Time_Pay_Money=0
        self.final_EMI_Ammount=0
        self.Reaming_Money=0
        self.Reaming_Months=0
        self.Loan_Status=False
        self.Loan_id=0

    def Show_Account_Detail(self):
            print("\n-----------------------------\n")
            print(f"Account  Number : {self.Account_Number}")
            print(f"Account  Password : {self.Account_Password}")
            print(f"Account  Name : {self.Account_Name}")
            print(f"Account  Balance : {self.Account_Balance}")
            print(f"Account  Transfer Money  : {self.Account_Transfer_Money}")
            print(f"Account  Withdraw Money  : {self.Account_Withdraw_Money}")
            print("\n-----------------------------\n")



       