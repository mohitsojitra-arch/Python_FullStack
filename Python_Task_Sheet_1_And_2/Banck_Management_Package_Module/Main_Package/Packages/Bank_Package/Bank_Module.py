class Bank:
    def __init__(self,Bank_Name,Bank_Address,Bank_Balance,Accounts):
        self.Bank_Name=Bank_Name
        self.Bank_Address=Bank_Address
        self.Bank_Balance=Bank_Balance
        self.Bank_All_User=list()
        self.Loan_Id=4573

        for i in range(0,len(Accounts),1):
            if Accounts[i].Bank_Name==self.Bank_Name:
                temp={
                    "Account Holder Name":Accounts[i].Account_Name,
                    "Account_Number":Accounts[i].Account_Number,
                    "Account_Balance":Accounts[i].Account_Balance,
                    "Account_Password":Accounts[i].Account_Password,
                }
                self.Bank_All_User.append(temp)

                
            


