import string 
import random

charactor=string.punctuation + string.digits + string.ascii_letters



my_password="078127"
balance=20000


for i in range(0,3):
    user_password=input("Enter your password: ")
    if user_password==my_password:
        print("----- WELCOME -----")
        further_operation=int(input("For further operations please press '1' , if you don't want to continuse please press '0':  "))
        if further_operation==1:
            operation_1=int(input("please press \n 1.deposite \n 2.withdrawal \n 3.Exit \n"))
            if operation_1==1:
                print("please put your money down side of the ATM ")
                deposit_amount=int(input("Conform the amount by writting it down: "))
                conformation=int(input("Conform your Balance by press 1: "))
                if conformation==1:
                    balance+=deposit_amount
                    print("---> counting please wait...")
                    print(f"the total amount which is recived is {deposit_amount}TL ")
                    conformation=int(input("To conform please enter '1': "))
                    if conformation==1:
                        print(f"Thank you, Your current bank balance is {balance}TL")
                        break 
        
            elif operation_1==2:
                withdraw_amount=int(input("Enter the amount of Money: "))
                if withdraw_amount<=balance:
                    print("please take your money from the down side of the ATM ")
                    balance-=withdraw_amount
                    print(f"Your remaining balance is {balance}")
                    break
                else:
                    print("your acount does not have suffcient amount of money please try agin")
                    break 
            elif operation_1==3:
                break
            else:
                print("Something went wrong please try agin later.")
        else:
            print("Thank you")
            break 
                    

 
    print("try agin")

    


print("--------------------------------------------------------------------------------")
print("Thank you for using this ATM")
print()

