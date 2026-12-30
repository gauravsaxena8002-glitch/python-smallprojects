print("============================")
print(" PERSONAL EXPENSE TRACKER")
print("============================")
print("1.ADD EXPENSE\n2.VIEW ALL EXPENSE\n3.VIEW EXPENSES BY CATEGORY\n4.CALCULATE TOTAL EXPENSE\n5.VIEW HIGHEST EXPENSE\n6.VIEW LOWEST EXPENSE\n7.DELETE EXPENSE\n8.EXIT")
print()

expenses=[]


def add_expense():
    amount=int(input("Enter amount:"))
    category=input("Enter category:").lower()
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
    if len(expenses)!=0:
        for expense in expenses:

            print("amount: Rs ",expense["amount"])
            print("category: ",expense["category"])
            print("description: ",expense["description"])
            print()
        print("============================")
    else:
        print()
        print("No Expense added yet")
        print()
        print("============================")
        
def view_exp_catygory():
    category=input("Enter Category:").lower()
    found = False
    print()
    print("============================")
    print("category:",category)
    print("============================")
    if len(expenses)!=0:
        for expense in expenses:
            if expense["category"]==category:
                found = True
                print("amount:",expense["amount"],"\ndescription:",expense["description"])
        print("============================")
        print()
    else:
         print()
         print("No Expense added yet")
         print()
         print("============================")

    if found == False:
        print("No expense in this category")

       
        
       
def total_expense():
    total=0
    if expenses!=0:
        for expense in expenses:
            total+=expense["amount"]
        print()
        print("============================")
        print( "Total Expense: Rs ",total)
        print("============================")
        print()
    else:
        print()
        print("No Expense added yet")
        print()

def highest_expense():

    if len(expenses)!=0:
        highest= expenses[0]
        for expense in expenses:
            if expense["amount"]>highest["amount"]:
                highest=expense

        print()
        print("====================================================================================")
        print("Highest Expense:",highest)
        print("====================================================================================")
        print()
    else:
        print()
        print("No Expense added yet")
        print()
        
        

def lowest_expense():

    if len(expenses)!=0:
        lowest= expenses[0]
        for expense in expenses:
            if expense["amount"]<lowest["amount"]:
                lowest=expense
        
        print()
        print("====================================================================================")
        print("Lowest Expense:",lowest)
        print("====================================================================================")
        print()
    else:
        print()
        print("No Expense added yet")
        print()
        

def del_expense():

    if len(expenses)!=0:
        print("============================")
        print("        ALL EXPENSES        ")
        print("============================")
        for i, expense in enumerate(expenses, start=1):
        
                print(i,".","amount: Rs ",expense["amount"])
                print("    category: ",expense["category"])
                print("    description: ",expense["description"])
                print()
                
        print("============================")
            

        
        while True:
            n=int(input("Enter the Index of expense you want to remove:"))
            if n >=1 and n <= len(expenses):
                expenses.pop(n-1)
                ask=input("do you want to remove another expense:(yes/no)")

                if ask.lower()=="yes":
                    print("============================")
                    print("        ALL EXPENSES        ")
                    print("============================")
                    for i, expense in enumerate(expenses, start=1):
                    
                            print(i,".","amount: Rs ",expense["amount"])
                            print("    category: ",expense["category"])
                            print("    description: ",expense["description"])
                            print()
                            
                    print("============================")
                else:

                    break
        


    else:
        print()
        print("No Expense added yet")
        print()
        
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



