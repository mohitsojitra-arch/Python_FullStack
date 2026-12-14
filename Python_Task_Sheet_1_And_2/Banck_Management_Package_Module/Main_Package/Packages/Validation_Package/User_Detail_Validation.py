def Check_User_Name():
    check_name=True

    while check_name:
        print("Enter Name : (Minimum 4 Character Name : Allowed Only One Space : )")
        name=input()
        print("\n----------------------\n")
        name=name.strip()
        space=0
        
        for i in name:
            if i ==" ":
                space+=1
        
        if space==1:
            if name=="" or len(name)<=3:
                check_name=True
                print("Enter Valid Name :")
                print("\n----------------------\n")
            else:
                return name

        

def Check_User_age():

        check_age=True

        while check_age:
            try:
                print("Enter Age : Age > 1 and Age < 100")
                age=int(input())
                print("\n----------------------\n")

                if age<=0 or age>100:
                    check_age=True

                    print("Enter Valid Age : ")
                    print("\n----------------------\n")
                else:
                    return age
            except:
                print("Enter Only Number : ")
                print("\n----------------------\n")

def Check_User_Password():
        
        check_password=True
        while check_password:
            print("Enter Password :  ( Total 8 Character + Digit + UpperCase + LowerCase + Special Character(!,@,#,$,&,*)  + Not Allowed Space : )")
            password=input()
            print("\n----------------------\n")

            pass_alpha=False
            pass_ALPHA=False
            pass_num=False 
            pass_unique_character=False
            check_len=False
            check_space=False

            if len(password)<8:
                check_len=True
            
            for i in password:
                if i==" ":
                    check_space=False
                    break
            else:
                check_space=True
            
            for i in password:
                if i>='a' and i<='z':
                    pass_alpha=True
                elif i>='A' and i<='Z':
                    pass_ALPHA=True
                elif i>='0' and i<='9':
                    pass_num=True
                elif i=='!' or i=='@' or i=='#' or i=='$' or i=='&' or i=='*':
                    pass_unique_character=True

            if pass_alpha and pass_ALPHA and pass_num and pass_unique_character and check_password and check_space:
                return password
            else:
                check_password=True