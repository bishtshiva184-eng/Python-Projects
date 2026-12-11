balance = 1000

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        money = int(input("Enter amount: "))
        balance = balance + money
        print("Money deposited")

    elif ch == "2":
        money = int(input("Enter amount: "))
        if money <= balance:
            balance = balance - money
            print("Money withdrawn")
        else:
            print("Insufficient balance")

    elif ch == "3":
        print("Your balance is:", balance)

    elif ch == "4":
        print("Thank you")
        break

    else:
        print("Wrong choice")
