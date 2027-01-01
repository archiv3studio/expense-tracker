#Expense tracker

# git practice
# second change
import json
import os


FILE = "expenses.json"


def savejson():
    with open(FILE, "w") as f:
        json.dump(expense, f, indent=4)


def loadjson():
    try:
        if os.path.exists(FILE):
            with open(FILE, "r") as f:
                return json.load(f)
        return []
    except json.JSONDecodeError:
        print ("data was not found.\n starting with a fresh data")
        expense = []
        return expense

expense = loadjson()


def get_number(prompt, kind):
    while True:
        try:
            return kind(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def addto():
    itemadded = input("Add item\n> ")
    priceofitem = get_number("Price of item.\n> ", float)
    amountitem = get_number("Amount of item you bought.\n> ", int)
    expense.append({"item": itemadded, "price": priceofitem, "amount": amountitem})
    savejson()

    print(f"\nItem added: {itemadded}")
    print(f"Price: {priceofitem}")
    print(f"Amount: {amountitem}")
    print(f"Cost: {priceofitem * amountitem:}")


def remove():
    if not expense:
        print("No expenses to remove.")
        return

    for e in expense:
        print(f'{e["item"]} - {e["amount"]} x {e["price"]}')

    name = input("Name of item to remove\n> ")

    for e in expense:
        if e["item"].lower() == name.lower():
            expense.remove(e)
            savejson()
            print(f"Removed: {e['item']}")
            return

    print("Item not found.")


def show():
    if not expense:
        print("No expenses yet.")
        return
    total = 0
    for e in expense:
        cost = e["price"] * e["amount"]
        total += cost
        print(f'{e["item"]}: {e["amount"]} x {e["price"]:.2f} = {cost:.2f}')
    print(f"Total: {total:.2f}")


while True:
    show()
    print("\nexpense tracker")
    print("1. Add item")
    print("2. Show expenses")
    print("3. Remove item")
    print("4. Remove all items")
    print("5. Quit")
    choice = input("> ")

    if choice == "1":
        addto()
    elif choice == "2":
        show()
    elif choice == "3":
        remove()
    elif choice == "4":
        answer = input("Do you want to remove all the items?\nIf so enter yes.\n> ").lower()
        if answer == "yes":
             print("Removing all items...")
             expense = []
             savejson()
        elif answer == "":
            choice = input("You did not enter anything.\nEnter again to go back to the menu.")
        else:
            print("Nothing was removed")
    elif choice == "5":
        savejson()
        break
    elif choice == "":
        choice = input(
            "You did not enter anything.\n"
            "Enter nothing to exit the program,\n"
            "or enter anything to go back.\n> "
        ).strip()

        if choice == "":
            savejson()
            break
        else:
            print("You are now back.")
    else:
        print("That option not found")