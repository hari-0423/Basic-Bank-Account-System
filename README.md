```markdown
# Bank Account Management System 🏦

A lightweight, fully interactive Command Line Interface (CLI) banking system implemented in Python. This application allows users to create unique accounts, make secure deposits and withdrawals, view detailed transaction histories, and persist data by exporting account details directly to a CSV file.

---

## 🚀 Features

* **Dynamic Account Creation**: Automatically generates a secure, unique 8-digit account number.
* **Smart Input Validation**: Enforces strict verification patterns (e.g., 10-digit phone number validation) to prevent dirty data.
* **Action Confirmations**: Prompts for double-confirmation before completing crucial actions like creating accounts or depositing funds.
* **Live Transaction History**: Tracks up to the last 5 transactions per account with timestamps, activity types (Deposit/Withdrawal), and rolling post-balance updates.
* **Robust Error Handling**: Safely processes incorrect types (e.g., letters in numeric fields) to prevent script crashes.
* **Export to CSV**: Safely exports the complete register of registered accounts to a structured CSV file for external reporting.

---

## 🛠️ Installation & Setup

### Prerequisites
Make sure you have [Python 3.x](https://www.python.org/downloads/) installed on your machine.

### Steps
1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/bank-account-system.git
   cd bank-account-system
   ```

2. **Run the Application**:
   ```bash
   python main.py
   ```

---

## 📖 How to Use

Upon launching, the interactive menu presents 8 distinct choices:

```text
==================================================
               BANK ACCOUNT SYSTEM                
==================================================

1. Create Account
2. Check Account Details
3. Deposit Money
4. Withdraw Money
5. Check Balance
6. View Last 5 Transactions
7. Save Accounts to CSV
8. Exit
==================================================
```

### Workflow Example:
1. Select **`1`** to create a profile. Fill in your details (Name, Phone, Gender, DOB/Age).
2. Note your generated unique account number.
3. Choose **`3`** to credit money into your account, or **`4`** to withdraw (with real-time insufficient balance checks!).
4. Choose **`7`** before exiting to archive all active accounts locally to a file (defaults to `accounts.csv`).

---

## 📁 Codebase Structure

* `main.py` - Contains the core execution loop, helper sub-routines, `BankAccount`, and `BankSystem` classes.
* `accounts.csv` - *(Auto-generated)* Persisted tabular balance register.
```