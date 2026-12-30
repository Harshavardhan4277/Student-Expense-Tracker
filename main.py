import expenses

while True:
    print("====Student Expense Tracker===\n")
    print("Enter your requirement : ")
    print("1. View Expenses")
    print("2. Add Expenses")
    print("3. Exit")
    clicked=int(input("Enter your choice :"))
    if clicked==3:
        print("Successfully Exited")
        break
    elif clicked==2:
        expenses.add_expense()
    elif clicked==1:
        expenses.view_expenses()
