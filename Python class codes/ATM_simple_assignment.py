# Simple ATM Machine Simulation

# Initial account balance
balance = 1000.0


print("--- WELCOME TO THE ATM ---")

is_running = True

    # Main menu loop
while is_running:
    print("\n=== ATM MENU ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
        
    choice = input("Choose an option (1-4): ")
        
    # Option 1: Check Balance
    if choice == "1":
        print(f"Your current balance is: ${balance:.2f}")
            
    # Option 2: Deposit Money
    elif choice == "2":
        amount = float(input("Enter amount to deposit: $"))
        if amount > 0:
            balance = balance + amount
            print(f"Successfully deposited ${amount:.2f}")
            print(f"New balance: ${balance:.2f}")
        else:
            print("Invalid amount. Deposit must be greater than $0.")
                
    # Option 3: Withdraw Money
    elif choice == "3":
        amount = float(input("Enter amount to withdraw: $"))
        if amount <= 0:
            print("Invalid amount. Withdrawal must be greater than $0.")
        elif amount > balance:
            print("Insufficient funds! You cannot withdraw more than your balance.")
        else:
            balance = balance - amount
            print(f"Successfully withdrew ${amount:.2f}")
            print(f"Remaining balance: ${balance:.2f}")
                
    # Option 4: Exit
    elif choice == "4":
        print("Thank you for using the ATM. Goodbye!")
        is_running = False
            
    else:
        print("Invalid option selected. Please try again.")

