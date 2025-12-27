#
bank_accounts = {}


def create_account():
    acc_no = input("Enter account number: ")
    if acc_no in bank_accounts:
        print("Account already exists!")
        return
    name = input("Enter account holder name: ")
    balance = float(input("Enter initial deposit: "))

    bank_accounts[acc_no] = {"name": name, "balance": balance}
    print("Account created successfully!")


def delete_account():
    acc_no = input("Enter account number to delete: ")
    if acc_no not in bank_accounts:
        print("Account not found!")
        return
    del bank_accounts[acc_no]
    print("Account deleted successfully!")


#
def update_account():
    acc_no = input("Enter account number: ")
    if acc_no not in bank_accounts:
        print("Account not found!")
        return

    new_name = input("Enter new account holder name: ")
    bank_accounts[acc_no]["name"] = new_name
    print("Account updated successfully!")


def deposit():
    acc_no = input("Enter account number: ")
    if acc_no not in bank_accounts:
        print("Account not found!")
        return

    amount = float(input("Enter deposit amount: "))
    bank_accounts[acc_no]["balance"] += amount
    print("Deposit successful!")


def withdraw():
    acc_no = input("Enter account number: ")
    if acc_no not in bank_accounts:
        print("Account not found!")
        return

    amount = float(input("Enter withdrawal amount: "))
    if amount > bank_accounts[acc_no]["balance"]:
        print("Insufficient balance!")
        return

    bank_accounts[acc_no]["balance"] -= amount
    print("Withdrawal successful!")


def display_accounts():
    if not bank_accounts:
        print("No accounts found.")
        return

    for acc_no, info in bank_accounts.items():
        print(f"Account: {acc_no}, Name: {info['name']}, Balance: {info['balance']}")


def main():
    while True:
        print("\n----> BANK SYSTEM MENU <----")
        print("1. Create Account")
        print("2. Delete Account")
        print("3. Update Account")
        print("4. Deposit")
        print("5. Withdraw")
        print("6. Display Accounts")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            delete_account()
        elif choice == "3":
            update_account()
        elif choice == "4":
            deposit()
        elif choice == "5":
            withdraw()
        elif choice == "6":
            display_accounts()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


main()
