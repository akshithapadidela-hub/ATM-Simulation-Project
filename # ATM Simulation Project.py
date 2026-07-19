# ATM Simulation Project

username = "akshu"
password = "1023"

balance = 10000
transactions = []

def login():
    user = input("Enter Username: ")
    pwd = input("Enter Password: ")

    if user == username and pwd == password:
        print("Login Successful!")
        return True
    else:
        print("Invalid Username or Password")
        return False

def check_balance():
    print("Current Balance:", balance)

def deposit():
    global balance
    amount = int(input("Enter Deposit Amount: "))
    balance += amount
    transactions.append("Deposited ₹" + str(amount))
    print("Amount Deposited Successfully")

def withdraw():
    global balance
    amount = int(input("Enter Withdraw Amount: "))
    if amount <= balance:
        balance -= amount
        transactions.append("Withdrawn ₹" + str(amount))
        print("Please Collect Your Cash")
    else:
        print("Insufficient Balance")

def mini_statement():
    print("\n----- Mini Statement -----")
    if transactions:
        for t in transactions:
            print(t)
    else:
        print("No Transactions")
    print("Available Balance:", balance)

if login():
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Mini Statement")
        print("5. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            mini_statement()
        elif choice == "5":
            print("Thank You! Visit Again.")
            break
        else:
            print("Invalid Choice")