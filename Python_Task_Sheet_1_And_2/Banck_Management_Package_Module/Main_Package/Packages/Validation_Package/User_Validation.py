def Login_Validation(Accounts): 
    print("Enter Account Number : ")
    ac_number=int(input())

    print("Enter Account Password : ")
    ac_password=int(input())

    for i in range(0,len(Accounts),1):
        if Accounts[i].Account_Number==ac_number and Accounts[i].Account_Password==ac_password:
            return i

    return -1


def Ammount_Validation(money):
    if money>=1:
        return 1
    else:
        return -1