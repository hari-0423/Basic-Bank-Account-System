import random
import csv
from datetime import datetime

class BankAccount:
    def __init__(self, account_number, name, phone, gender, dob):
        self.account_number = account_number
        self.name = name
        self.phone = phone
        self.gender = gender
        self.dob = dob
        self.balance = 0.0
        self.transactions = []  # List to store transactions

    def add_transaction(self, type_of_transaction, amount):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append({
            'timestamp': timestamp,
            'type': type_of_transaction,
            'amount': amount,
            'balance_after': self.balance
        })

    def display_details(self):
        print(f"\n-------------- Account Details --------------")
        print(f"Account Number : {self.account_number}")
        print(f"Name           : {self.name}")
        print(f"Phone          : {self.phone}")
        print(f"Gender         : {self.gender}")
        print(f"DOB / Age      : {self.dob}")
        print(f"Current Balance: ${self.balance:.2f}")

    def display_transactions(self):
        print(f"\n--- Last 5 Transactions for Account {self.account_number} ---")
        if not self.transactions:
            print("No transactions found.")
            return

        # Get last 5 transactions
        last_five = self.transactions[-5:]
        for idx, tx in enumerate(last_five, 1):
            print(f"{idx}. [{tx['timestamp']}] {tx['type']}: ${tx['amount']:.2f} (Balance: ${tx['balance_after']:.2f})")

class BankSystem:
    def __init__(self):
        self.accounts = {}

    def generate_unique_account_number(self):
        while True:
            num = random.randint(10000000, 99999999)
            if num not in self.accounts:
                return num

    def create_account(self):
        print("\n-------------- Create Account --------------")
        name = input("Enter your name: ").strip()
        
        # Loop for validating a 10-digit phone number
        while True:
            phone = input("Enter your phone number (10 digits): ").strip()
            if phone.isdigit() and len(phone) == 10:
                break
            else:
                print("Invalid phone number! It must be exactly 10 digits with no spaces or special characters. Please try again.")

        gender = input("Enter your gender: ").strip()
        dob = input("Enter your Age or Date of Birth (DOB): ").strip()

        print("\nReview your details:")
        print(f"Name: {name}")
        print(f"Phone: {phone}")
        print(f"Gender: {gender}")
        print(f"DOB/Age: {dob}")

        confirm = input("Do you want to confirm these details? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            acc_num = self.generate_unique_account_number()
            new_account = BankAccount(acc_num, name, phone, gender, dob)
            self.accounts[acc_num] = new_account
            print(f"\nAccount created successfully with zero balance!")
            print(f"Your Account Number is: {acc_num}")
        else:
            print("\nAccount creation cancelled.")

    def check_account_details(self):
        print("\n-------------- Check Account Details --------------")
        try:
            acc_num = int(input("Enter your account number: "))
            if acc_num in self.accounts:
                self.accounts[acc_num].display_details()
            else:
                print("Account not found.")
        except ValueError:
            print("Invalid account number format.")

    def deposit_money(self):
        print("\n-------------- Deposit Money --------------")
        try:
            acc_num = int(input("Enter your account number: "))
            if acc_num in self.accounts:
                account = self.accounts[acc_num]
                print(f"Confirm Account Holder: {account.name}")
                confirm = input("Is this correct? (yes/no): ").strip().lower()
                if confirm in ['yes', 'y']:
                    amount = float(input("Enter amount to deposit: "))
                    if amount > 0:
                        account.balance += amount
                        account.add_transaction("DEPOSIT", amount)
                        print(f"Successfully deposited ${amount:.2f}.")
                        print(f"Current Balance: ${account.balance:.2f}")
                    else:
                        print("Deposit amount must be positive.")
                else:
                    print("Deposit cancelled.")
            else:
                print("Account not found.")
        except ValueError:
            print("Invalid input.")

    def withdraw_money(self):
        print("\n-------------- Withdraw Money --------------")
        try:
            acc_num = int(input("Enter your account number: "))
            if acc_num in self.accounts:
                account = self.accounts[acc_num]
                print(f"Current Balance: ${account.balance:.2f}")
                amount = float(input("Enter amount to withdraw: "))
                if amount > 0:
                    if account.balance >= amount:
                        account.balance -= amount
                        account.add_transaction("WITHDRAWAL", amount)
                        print(f"Successfully withdrew ${amount:.2f}.")
                        print(f"New Balance: ${account.balance:.2f}")
                    else:
                        print("Insufficient balance!")
                else:
                    print("Withdrawal amount must be positive.")
            else:
                print("Account not found.")
        except ValueError:
            print("Invalid input.")

    def check_balance(self):
        print("\n-------------- Check Balance --------------")
        try:
            acc_num = int(input("Enter your account number: "))
            if acc_num in self.accounts:
                print(f"Account Holder: {self.accounts[acc_num].name}")
                print(f"Current Balance: ${self.accounts[acc_num].balance:.2f}")
            else:
                print("Account not found.")
        except ValueError:
            print("Invalid input.")

    def view_last_transactions(self):
        print("\n-------------- View Transactions --------------")
        try:
            acc_num = int(input("Enter your account number: "))
            if acc_num in self.accounts:
                self.accounts[acc_num].display_transactions()
            else:
                print("Account not found.")
        except ValueError:
            print("Invalid input.")

    def save_accounts_to_csv(self):
        print("\n-------------- Save Accounts to CSV --------------")
        if not self.accounts:
            print("No accounts available to save.")
            return
        
        filename = input("Enter CSV filename (e.g., accounts.csv): ").strip()
        if not filename:
            filename = "accounts.csv"
        if not filename.endswith('.csv'):
            filename += '.csv'

        try:
            with open(filename, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Account Number', 'Name', 'Phone', 'Gender', 'DOB/Age', 'Balance'])
                for acc_num, account in self.accounts.items():
                    writer.writerow([account.account_number, account.name, account.phone, account.gender, account.dob, account.balance])
            print(f"Successfully saved {len(self.accounts)} account(s) to '{filename}'.")
        except Exception as e:
            print(f"An error occurred while saving to CSV: {e}")

def main():
    bank = BankSystem()
    while True:
        print("\n")
        print("==================================================")
        print("               BANK ACCOUNT SYSTEM                ")
        print("==================================================")
        print("\n")
        print("1. Create Account")
        print("2. Check Account Details")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. View Last 5 Transactions")
        print("7. Save Accounts to CSV")
        print("8. Exit")
        print("\n==================================================")

        try:
            choice = int(input("Enter your choice(1-8) :-   "))
        except ValueError:
            print("\nInvalid choice. Please enter a number between 1 and 8.")
            continue

        if choice == 1:
            bank.create_account()
        elif choice == 2:
            bank.check_account_details()
        elif choice == 3:
            bank.deposit_money()
        elif choice == 4:
            bank.withdraw_money()
        elif choice == 5:
            bank.check_balance()
        elif choice == 6:
            bank.view_last_transactions()
        elif choice == 7:
            bank.save_accounts_to_csv()
        elif choice == 8:
            print("\nThank You for using Bank Account System!")
            break
        else:
            print("\nInvalid choice. Please try again.")

# Starting program
main()
