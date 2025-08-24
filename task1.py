user_db= {
        "name":"justice yusuf",
        "pin": 9030,
        "balance": 30000,
        }
user_pin = int(input("Enter your pin to continue the transaction\n"))
if user_pin ==user_db["pin"]:
    print("login successful")

    


    output = """
   *---------------------------------------*
   |      Login and Register Portal        |
   |   _______________________________    |
         commands:
       enter " airtime" to buy airtime
   |   enter "withdraw" to login              |
   |   enter "register" to register        |
   *---------------------------------------*

"""
command = input(output).lower()
if command=="withdraw":
    amount =float(input("Enter the amount you want to withdraw\n"))
    if  amount > user_db["balance"]:
         print("insufficient fund please fund your account to continue the transaction")
    else:
        print("transaction successful")
        new_balance = user_db["balance"] -amount
        print(user_db["name"])
        print(f"the remaing balance is: {new_balance:,}")
else:
    print("invalid command")



if command == "airtime":
    print("do yo want to buy airtime for self or others")
    comm = input(" enter self or other to continue:'\n")
    
    if comm == "self":
        amount_buy =float(input("enter the amount you want to buy the airtime\n"))
        new_bal = user_db["balance"]-amount_buy
        print("transaction successful")
        print(f"the remaining balance is:{new_bal:,}")


    elif comm == "others":
        phone_number = (input("enter the phone number\n"))
        if len(phone_number)==11:
            amount2 =float(input("enter the amount\n"))
            new_amount =user_db["balance"] -amount2
            print("transaction successful")
            print("the remaining balance is:",new_amount)
        else:
             print("invalide phone number")
    else:
        print("invalid option. Choose self or others")



        

else:
    print("you enter a wrong command")
