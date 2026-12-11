# Financial Record Management System

import json
import os

# File name where transactions will be stored
FILE_NAME = "transactions.json"

# List to store all transactions
transactions = []

# Function to load transactions from file
def load_transactions():

    global transactions

    # Check if file already exists
    if os.path.exists(FILE_NAME):

        with open(FILE_NAME, "r") as file:

            data = file.read()

            # If file is not empty
            if data:
                transactions = json.loads(data)

            else:
                transactions = []

    else:
        transactions = []

# Function to save transactions into file
def save_transactions():

    with open(FILE_NAME, "w") as file:

        json.dump(transactions, file, indent=4)

# Function to generate unique ID
def generate_id():

    if len(transactions) == 0:
        return 1

    # Get highest existing ID
    last_id = max(transaction["id"] for transaction in transactions)

    return last_id + 1

# Function to add transaction
def add_transaction():

    print("\n--- Add Transaction ---")

    date = input("Enter date: ")

    amount = float(input("Enter amount: "))

    description = input("Enter description: ")

    # Create transaction dictionary
    transaction = {
        "id": generate_id(),
        "date": date,
        "amount": amount,
        "description": description
    }

    # Add transaction into list
    transactions.append(transaction)

    # Save data into file
    save_transactions()

    print("Transaction added successfully!")

# Function to view all transactions
def view_transactions():

    print("\n--- All Transactions ---")

    # Check if list is empty
    if len(transactions) == 0:

        print("No transactions found.")
        return

    # Display headings
    print("ID\tDate\t\tAmount\tDescription")

    print("-" * 50)

    # Loop through transactions
    for transaction in transactions:

        print(
            transaction["id"],
            "\t",
            transaction["date"],
            "\t",
            transaction["amount"],
            "\t",
            transaction["description"]
        )

# Function to search transactions
def search_transaction():

    print("\n--- Search Transaction ---")

    print("1. Search by Amount")
    print("2. Search by Description")
    print("3. Search by Date")

    choice = input("Enter choice: ")

    found = []

    # Search by amount
    if choice == "1":

        amount = float(input("Enter amount: "))

        for transaction in transactions:

            if transaction["amount"] == amount:
                found.append(transaction)

    # Search by description
    elif choice == "2":

        keyword = input("Enter description keyword: ").lower()

        for transaction in transactions:

            if keyword in transaction["description"].lower():
                found.append(transaction)

    # Search by date
    elif choice == "3":

        date = input("Enter date: ")

        for transaction in transactions:

            if transaction["date"] == date:
                found.append(transaction)

    else:
        print("Invalid option.")
        return

    # Display results
    if len(found) > 0:

        print("\nMatching Transactions:")

        for transaction in found:

            print(
                "ID:", transaction["id"],
                "| Date:", transaction["date"],
                "| Amount:", transaction["amount"],
                "| Description:", transaction["description"]
            )

    else:
        print("No matching transactions found.")


# Function to update transaction
def update_transaction():

    print("\n--- Update Transaction ---")

    transaction_id = int(input("Enter transaction ID: "))

    for transaction in transactions:

        if transaction["id"] == transaction_id:

            transaction["date"] = input("Enter new date: ")

            transaction["amount"] = float(
                input("Enter new amount: ")
            )

            transaction["description"] = input(
                "Enter new description: "
            )

            save_transactions()

            print("Transaction updated successfully!")

            return

    print("Transaction not found.")


# Function to delete transaction
def delete_transaction():

    print("\n--- Delete Transaction ---")

    transaction_id = int(input("Enter transaction ID: "))

    for transaction in transactions:

        if transaction["id"] == transaction_id:

            confirm = input(
                "Are you sure you want to delete? (yes/no): "
            )

            if confirm.lower() == "yes":

                transactions.remove(transaction)

                save_transactions()

                print("Transaction deleted successfully!")

            else:
                print("Deletion cancelled.")

            return

    print("Transaction not found.")

# Main menu function
def main():

    # Load old transactions when program starts
    load_transactions()

    while True:

        print("\n===== Financial Record Management System =====")

        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Search Transaction")
        print("4. Update Transaction")
        print("5. Delete Transaction")
        print("6. Exit")

        choice = input("Enter your choice: ")

        # Call functions according to choice
        if choice == "1":

            add_transaction()

        elif choice == "2":

            view_transactions()

        elif choice == "3":

            search_transaction()

        elif choice == "4":

            update_transaction()

        elif choice == "5":

            delete_transaction()

        elif choice == "6":

            print("Program closed.")
            break

        else:
            print("Invalid choice.")


# Start program
main()