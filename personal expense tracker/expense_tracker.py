print("============================")
print(" PERSONAL EXPENSE TRACKER")
print("============================")
print("1.ADD EXPENSE\n2.VIEW ALL EXPENSE\n3.VIEW EXPENSES BY CATYGORY\n4.CALCULATE TOTAL EXPENSE\n5.VIEW HIGHEST EXPENSE\n6.VIEW LOWEST EXPENSE\n7.DELETE EXPENSE\n8.EXIT")
print()

expenses=[]


def add_expense():
    amount=int(input("Enter amount:"))
    category=input("Enter category:")
    description=input("Enter description:")

    expense={
        "amount":amount,
        "category":category,
        "description":description
    }

    expenses.append(expense)

def view_expense():

    print("============================")
    print("        ALL EXPENSES        ")
    print("============================")
    for expense in expenses:
        print("amount: Rs",expense["amount"])
        print("category: Rs",expense["category"])
        print("description: Rs",expense["description"])
        print()
    print("============================")

def view_exp_catygory():
    pass

def total_expense():
    pass

def highest_expense():

    pass

def lowest_expense():

    pass

def del_expense():
    pass
while True:
    choice = int(input("enter your choice:"))
    match choice:
        case 1:
            add_expense()
        case 2:
            view_expense()
        case 3:
            view_exp_catygory()
        case 4:
            total_expense()
        case 5:
            highest_expense()
        case 6:
            lowest_expense()
        case 7:
            del_expense()
        case 8:
            print("thanks!!")
            break
        case _:
            print("Invalid Choice")



