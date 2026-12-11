# Financial Record Management System

import json
import os

# File Name
FILE_NAME = "transactions.json"


# Load Data
def load_transactions():

    if os.path.exists(FILE_NAME):

        file = open(FILE_NAME, "r")

        data = file.read()

        if data != "":

            transactions = json.loads(data)

        else:
            transactions = []

        file.close()

    else:
        transactions = []

    return transactions


# Save Data
def save_transactions(transactions):

    file = open(FILE_NAME, "w")

    json.dump(transactions, file, indent=4)

    file.close()


# Display Single Transaction
def display_transaction(t):

    print("-------------------")
    print("ID:", t.get("id"))
    print("Date:", t.get("date"))
    print("Amount:", t.get("amount"))
    print("Description:", t.get("description"))


# Add Transaction
def add_transaction(transactions):

    id = input("Enter ID: ")

    date = input("Enter Date: ")

    amount = input("Enter Amount: ")

    description = input("Enter Description: ")

    # Validation
    if id == "" or date == "" or amount == "" or description == "":

        print("All Fields Required")

        return

    transaction = {
        "id": id,
        "date": date,
        "amount": amount,
        "description": description
    }

    transactions.append(transaction)

    save_transactions(transactions)

    print("Transaction Added")


# View Transactions
def view_transactions(transactions):

    if len(transactions) == 0:

        print("No Transactions Found")

    else:

        for t in transactions:

            display_transaction(t)


# Search Transaction
def search_transaction(transactions):

    search_id = input("Enter ID to Search: ")

    found = False

    for t in transactions:

        if t["id"] == search_id:

            display_transaction(t)

            found = True

    if found == False:

        print("Transaction Not Found")


# Update Transaction
def update_transaction(transactions):

    update_id = input("Enter ID to Update: ")

    for t in transactions:

        if t["id"] == update_id:

            t["date"] = input("Enter New Date: ")

            t["amount"] = input("Enter New Amount: ")

            t["description"] = input("Enter New Description: ")

            save_transactions(transactions)

            print("Transaction Updated")

            return

    print("Transaction Not Found")


# Delete Transaction
def delete_transaction(transactions):

    delete_id = input("Enter ID to Delete: ")

    for t in transactions:

        if t["id"] == delete_id:

            transactions.remove(t)

            save_transactions(transactions)

            print("Transaction Deleted")

            return

    print("Transaction Not Found")


# Menu
def menu():

    print("\n===== Financial System =====")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Search Transaction")
    print("4. Update Transaction")
    print("5. Delete Transaction")
    print("6. Exit")


# Main Function
def main():

    transactions = load_transactions()

    while True:

        menu()

        choice = input("Enter Choice: ")

        if choice == "1":

            add_transaction(transactions)

        elif choice == "2":

            view_transactions(transactions)

        elif choice == "3":

            search_transaction(transactions)
            

        elif choice == "4":

            update_transaction(transactions)

        elif choice == "5":

            delete_transaction(transactions)

        elif choice == "6":

            print("Program Closed")

            break

        else:

            print("Invalid Choice")


# Run Program
main()