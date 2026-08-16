# I’ve built a menu-driven expense tracker that takes user input, stores data, displays the stored data, calculates totals and also gives a simple user friendly analysis.
expenses = []


def add_expense(expenses):
    
    while True:
        
        try:
            amount = int(input("Enter expense amount:"))
            expenses.append(amount)
            print("Expense added.✅")
            break
        
        except ValueError:
            print("Please enter a valid number.")


def view_expenses(expenses):
    
    if not expenses:
        print("No expenses entered yet")
    
    else:
        print("--All Expenses--")
        
        for e in expenses:
            print(e)
        print("Huge spender,are we😏")


def total_expenses(expenses):
    
    total = 0
    
    for e in expenses:
        total += e
    print("Total expenses:", total)


def analyze_expenses(expenses):
    
    if not expenses:
        print("No expenses to add")

    total = sum(expenses)
    
    while True:
        try:
            income = int(input("What's your income? "))

            
            if income > total:
                print(
                    "ANALYSIS: Your income is larger than your total expenses. Keep this up and don't forget to put some money in your savings! 😁👍")
            
            elif income < total:
                print(
                    "ANALYSIS: Your total expenses are larger than your income. You need to be more prudent in your spending!🧏🏼‍♂️")
            
            else:
                print(
                    "ANALYSIS: Your income and total expenses are equal. Try to save more next time!")
            break
        except ValueError:
            print("Enter a valid number")


def update_expenses(expenses):
    
    if not expenses:
        print("No expenses to edit")
        return
    print("---Expenses---")
    
    for i, e in enumerate(expenses):
        print(i, "->", e)
    
    while True:
        try:
            index = int(input("Enter an index to edit:"))
            if index < 0 or index >= len(expenses):
                print("Invalid index.")
            else:
                break
        except ValueError:
            print("Enter a number")
    
    while True:
        try:
            new_amount = int(input("Enter new amount:"))
            expenses[index] = new_amount
            print("Expense updated✅")
            break
        except ValueError:
            print("Enter a valid number")


def delete_expense(expenses):
    
    if not expenses:
        print("No expenses to delete")
        return
    print("---Expenses---")
    
    for i, e in enumerate(expenses):
        print(i, "->", e)
    
    while True:
        
        try:
            index = int(input("Enter an index to delete:"))
            
            if index < 0 or index >= len(expenses):
                print("Invalid index")
            
            else:
                removed = expenses.pop(index)
                print(f" Expense {removed} deleted✅")
                break
        
        except ValueError:
            print("Enter a valid number")

# ---------MENU LOOP-------


while True:
    
    print("\n---EXPENSE TRACKER---")
    print("1. Add expense")
    print("2. View expense")
    print("3. View total")
    print("4. Update an expense")
    print("5. Delete an expense")
    print("6. Analysis of total expenses")
    print("7. Exit")

    while True:
        
        try:
            choice = int(input("Select an option: "))
            
            if choice < 1 or choice > 7:
                print("Choose between 1 and 7")
            
            else:
                break
        
        except ValueError:
            print("Enter a valid number!")

    if choice == 1:
        add_expense(expenses)
    
    elif choice == 2:
        view_expenses(expenses)
    
    elif choice == 3:
        total_expenses(expenses)
    
    elif choice == 4:
        update_expenses(expenses)
    
    elif choice == 5:
        delete_expense(expenses)
    
    elif choice == 6:
        analyze_expenses(expenses)
    
    elif choice == 7:
        print("Thank you for using our app! 😁🙏🏼")
        break

