def Check_Balance(Accounts,User_index,amt):
        if amt<=Accounts[User_index].Account_Balance:
            return True
        else:
            return False