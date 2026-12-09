def Transaction_Record(Accounts,User_index):
    print("\n-----------------------------\n")
    for i in Accounts[User_index].Transaction_list:
        for k,v in i.items():
            print(f"{k} -> {v}")
        print("\n-----------------------------\n")