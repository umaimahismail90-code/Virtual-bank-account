balance=100
while True:
    print("VIRTUAL ACCOUNT")
    print("Enter 1 to check your balance")
    print("Enter 2 to withdraw money")
    print("Enter 3 to deposit")
    print("enter 4 to quit")
    print("---------------------------")
    choice=int(input("enter your choice:"))
    if choice==1:
        print("your account balance is:", balance,"$")
        print("---------------------")
    elif choice==2:
        amount=int(input("enter the amount:"))
        if amount>balance:
            print("insufficient balance")
            print("-------------------")
        else:
            print("withdrawal successfull")
            balance-=amount
            print("new balance:",balance,"$")
            print("☆☆☆☆☆☆☆☆☆☆☆☆☆")
    elif choice==3:
        deposit=int(input("input the deposit amount"))
        print("deposition successfull!")
        balance+=deposit
        print("new balance:",balance,"$")
        print ("☆☆☆☆☆☆☆☆☆☆☆☆☆")
    elif choice==4:
        break
    else:
        print("invalid input ,try again")
        
