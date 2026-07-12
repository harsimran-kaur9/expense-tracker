#--------Expense Tracker Project ----------------------
# Expense Tracker
# Beginner Python Project
# Created by Harsimran Kaur

expenses=[ ]  #list of expenses in the form of dictionary.
print("Welcome To Expense Tracker:")

while True:
    print("======MENU=====")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. View total expenses")
    print("4. Exit")

    choice=int(input("Please Enter Your Choice :"))

    #Add expenses code :
    if (choice==1):
        date=input("Enter the date for the expense: ")
        category=input("Enter the category of the expense (Food,Travel,Makeup,Books) : ")
        description=input("Enter other details if any: ")
        amount=float(input("Enter the amount here: "))

        expense={
            "date": date,
            "category" : category,
            "description": description,
            "amount": amount ,
        }

        #add this dictionary to the list of expense
        expenses.append(expense)
        print("\n Expense is added succesfully")
    
    #code for view all the expenses:
    elif (choice==2):
        if (len(expenses)==0):
            print("NO expenses have been added.")

        else:
            print("=== This Is Your Expense ===")
            count=1
            for eachKharcha in expenses:
                print(f"Expense {count} -> {eachKharcha['date']}, {eachKharcha['category']}, {eachKharcha['description']}, ₹{eachKharcha['amount']}")
                count=count+1

    #code for view total spending 
    elif (choice==3):
        total=0
        for eachKharcha in expenses:
            total=total+eachKharcha["amount"]
        print(" total expenses: ",total)

    #code for exit
    elif(choice==4):
        print("Thank you for using the tracker ! ")
        break
    else:
        print("Invalid choice ,try again ")

        
