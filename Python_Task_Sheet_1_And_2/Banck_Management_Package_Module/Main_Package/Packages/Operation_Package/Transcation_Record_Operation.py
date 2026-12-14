def Transaction_Record(Accounts,User_index):
    if len(Accounts[User_index].Transaction_list) :
        print("\n-----------------------------")
        print("| Transaction Record :      |")
        print("-----------------------------\n")
        for i in Accounts[User_index].Transaction_list:
            for k,v in i.items():
                print(f"{k} -> {v}")
            print("\n===================\n")
        print("\n-----------------------------\n")
    else:        
        print("\n-----------------------------")
        print("| Not Transcation Record :  |")
        print("-----------------------------\n")


    if  len(Accounts[User_index].Withdraw_Add_list):
            print("\n---------------------------------------")
            print("| Account Withdrwal and Add Record :  |")
            print("---------------------------------------\n")
            for i in Accounts[User_index].Withdraw_Add_list:
                for k,v in i.items():
                    print(f"{k}  {v}")
                print("\n===================\n")
            print("\n-----------------------------\n")
    else:        
        print("\n------------------------------------------")
        print("| Not Withdraw and Add Money Record :    |")
        print("------------------------------------------\n")