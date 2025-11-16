# Banking System

balance = 0  # Starting balance

while True:
    print("\n=== Banking System ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print(f"Your current balance is: ₦{balance}")

    elif choice == "2":
        amount = float(input("Enter amount to deposit: ₦"))
        if amount > 0:
            balance += amount
            print(f"₦{amount} deposited successfully!")
        else:
            print("Deposit amount must be greater than 0.")

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: ₦"))
        if amount > balance:
            print("Insufficient balance!")
        elif amount <= 0:
            print("Withdrawal amount must be greater than 0.")
        else:
            balance -= amount
            print(f"₦{amount} withdrawn successfully!")

    elif choice == "4":
        print("Thank you for using our banking with us. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
