# Financial Management System (File Handling Version)

FILE_NAME = "transactions.txt"

def create_file():
    file = open(FILE_NAME, "a")  
    file.close()

# Load Data from File
def load_data():
    transactions = []

    file = open(FILE_NAME, "r")

    for line in file:
        line = line.strip()
        if line:
            id, title, amount = line.split(",")
            transaction = {
                "id": id,
                "title": title,
                "amount": amount
            }
            transactions.append(transaction)

    file.close()
    return transactions


# Save Data to File
def save_data(transactions):

    file = open(FILE_NAME, "w")

    for t in transactions:
        line = t["id"] + "," + t["title"] + "," + t["amount"] + "\n"
        file.write(line)

    file.close()


# Add Transaction
def add_transaction(transactions):

    id = input("Enter ID: ")
    title = input("Enter Title: ")
    amount = input("Enter Amount: ")

    transaction = {
        "id": id,
        "title": title,
        "amount": amount
    }

    transactions.append(transaction)
    save_data(transactions)

    print("Transaction Added Successfully")


# View Transactions
def view_transactions(transactions):

    if len(transactions) == 0:
        print("No Transactions Found")

    else:
        for t in transactions:
            print("----------------")
            print("ID:", t["id"])
            print("Title:", t["title"])
            print("Amount:", t["amount"])


# Search Transaction
def search_transaction(transactions):

    search_id = input("Enter ID to Search: ")

    for t in transactions:
        if t["id"] == search_id:
            print("Transaction Found")
            print("ID:", t["id"])
            print("Title:", t["title"])
            print("Amount:", t["amount"])
            return

    print("Transaction Not Found")


# Update Transaction
def update_transaction(transactions):

    update_id = input("Enter ID to Update: ")

    for t in transactions:
        if t["id"] == update_id:

            t["title"] = input("Enter New Title: ")
            t["amount"] = input("Enter New Amount: ")

            save_data(transactions)

            print("Transaction Updated")
            return

    print("Transaction Not Found")


# Delete Transaction
def delete_transaction(transactions):

    delete_id = input("Enter ID to Delete: ")

    for t in transactions:
        if t["id"] == delete_id:

            transactions.remove(t)
            save_data(transactions)

            print("Transaction Deleted")
            return

    print("Transaction Not Found")


def main():

    create_file()  

    transactions = load_data()

    while True:
        print("\n===== Financial System =====")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Search Transaction")
        print("4. Update Transaction")
        print("5. Delete Transaction")
        print("6. Exit")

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