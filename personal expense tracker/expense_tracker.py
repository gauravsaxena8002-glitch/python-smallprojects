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
        print("amount: Rs ",expense["amount"])
        print("category: ",expense["category"])
        print("description: ",expense["description"])
        print()
    print("============================")

def view_exp_catygory():
    category=input("Enter Category:")
    found = False
    print()
    print("============================")
    print("category:",category)
    print("============================")
    for expense in expenses:
        if expense["category"]==category:
            found = True
            print("amount:",expense["amount"],"\ndescription:",expense["description"])
    print("============================")
    print()


    if found == False:
        print("No expense in this category")

       
        
       
def total_expense():
    total=0
    for expense in expenses:
        total+=expense["amount"]
    print()
    print("============================")
    print( "Total Expense: Rs ",total)
    print("============================")
    print()

def highest_expense():

    highest= expenses[0]["amount"]
    for expense in expenses:
        if expense["amount"]>highest:
            highest=expense["amount"]

    print()
    print("============================")
    print("Highest Expense:",highest)
    print("============================")
    print()

def lowest_expense():

    lowest= expenses[0]["amount"]
    for expense in expenses:
         if expense["amount"]<lowest:
             lowest=expense["amount"]
    
    print()
    print("============================")
    print("Lowest Expense:",lowest)
    print("============================")
    print()

def del_expense():

    expenses.pop()
    print(" All Expenses have been deleted")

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
            print("thanks for using my expense tracker!!")
            break
        case _:
            print("Invalid Choice")



