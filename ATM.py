balance = 1000
transactions = []

while True:
    print("\n===== ATM MENU =====")
    print("1. Display Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Statement")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Current Balance: ₹", balance)

    elif choice == "2":
        amount = int(input("Enter amount to deposit: "))
        balance += amount
        transactions.append(f"Deposited ₹{amount}")
        print("Amount deposited successfully")

    elif choice == "3":
        amount = int(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient Balance!")
        else:
            balance -= amount
            transactions.append(f"Withdrew ₹{amount}")
            print("Amount withdrawn successfully")

    elif choice == "4":
        print("\nTransaction Statement:")
        if not transactions:
            print("No transactions yet")
        else:
            for t in transactions:
                print(t)

    elif choice == "5":
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid choice!")
    
