# Expense Tracker Project

expensesList = []  # list of expenses in form of dictionary
print("Welcome to Expense tracker: Kharcha kmm kiya kr")

while True:
    print("=====Menu====")
    print("1. Add Expense ")
    print("2. View All Expense")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice: "))  # int isliye bcz
    # vo string h aur hume int m cahiye choice

# 1. add Expense ka code
    if (choice == 1):
        date = input("Enter the Date: ")
        category = input("What's The Type Of Category: ")
        description = input("Enter Short Description: ")
        amount = float(input("Enter the Amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

# now to add this expense into the list on line 1 we use append method
        expensesList.append(expense)
        print("Expenses added successfully")

# 2. View All Expense
    elif (choice == 2):
        if (len(expensesList) == 0):
            print("No Expenses")
        else:
            print("===Yeh h sara Expense ===")
            count = 1
            for eachKharcha in expensesList:
                # list ke items ko aese likhte h (neeche)
                print(
                    f"Kharcha Number {count} -> {eachKharcha["date"]}, {eachKharcha["category"]}, {eachKharcha["description"]}, {eachKharcha["amount"]}")
            count = count+1


# 3. View Total Spending
    elif (choice == 3):
        total = 0
        for eachKharcha in expensesList:
            total = total + eachKharcha["amount"]

        print("\n TOTAL KHARCHA = ", total)


# 4. EXIT
    elif (choice == 4):
        print("Thank You For Using This System")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")
