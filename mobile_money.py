# mobile_money.py

# Starting balance
balance = 0.0

# List to store transaction history
transactions = []

# Set a simple PIN
CORRECT_PIN = "1234"

# Function to show menu
def show_menu():
    print("\n=== Mobile Money Menu ===")
    print("1. Deposit money")
    print("2. Withdraw money")
    print("3. Send money")
    print("4. Check balance")
    print("5. Exit")

# PIN verification
attempts = 0
while attempts < 3:
    pin = input("Enter your 4-digit PIN: ")
    if pin == CORRECT_PIN:
        print("PIN accepted. Welcome!")
        break
    else:
        attempts += 1
        print(f"Incorrect PIN. Attempts left: {3 - attempts}")
else:
    print("Too many incorrect attempts. Exiting...")
    exit()

# Main program loop
while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        balance += amount
        transactions.append(f"Deposited: {amount}")
        print(f"Deposited: {amount}")

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient balance!")
        else:
            balance -= amount
            transactions.append(f"Withdrawn: {amount}")
            print(f"Withdrawn: {amount}")

    elif choice == "3":
        recipient = input("Enter recipient's phone number: ")
        amount = float(input("Enter amount to send: "))
        if amount > balance:
            print("Insufficient balance!")
        else:
            balance -= amount
            transactions.append(f"Sent {amount} to {recipient}")
            print(f"Sent {amount} to {recipient}")

    elif choice == "4":
        print(f"Current balance: {balance}")
        if transactions:
            print("\nTransaction history:")
            for t in transactions:
                print(t)
        else:
            print("No transactions yet.")

    elif choice == "5":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
