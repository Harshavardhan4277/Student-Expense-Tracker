expenses=[]

def add_expense():
    name=input("Enter the name of Expense :")
    amount=float(input("Enter the amount :"))
    category=input("Enter the category : ")

    expense={
        "Name":name,
        "Amount":amount,
        "Category":category
    }

    expenses.append(expense)

    print("Expense Added successfully !!!")

def view_expenses():
    if not expenses:
        print("List is empty.")
    else:
        for num,item in enumerate(expenses, start=1): #item holds the dictonary with every iteration and gives
            print(f"\n{num} Name : {item['Name']}")       #our required info using the key which we gave.
            print(f"Amount : {item['Amount']}")
            print(f"Category : {item['Category']}")
