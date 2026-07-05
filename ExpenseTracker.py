import json
from datetime import datetime
import os
import msvcrt
import shutil
def Close_file(expense):
    with open("Expenses.json","w")as File:
        json.dump(expense,File)
def Open_file():
    try:
        with open("Expenses.json","r")as File:
            expense=json.load(File)
            return expense
    except FileNotFoundError:
        return []
    except json.JSONDECODEERROR:
        shutil.copy("Expenses.json","Expenses.json.bak")
        print("Warning: Expenses.json was corrupted, backed up to Expenses.json.bak and starting fresh.")
        return []

def view_total():
    expenses = Open_file()
    if not expenses:
        print("No Expenses found")
        print("Enter any key to continue........")
        msvcrt.getch()
    else:
        total = sum(exp["amount"] for exp in expenses)
        print(f"Total Expenses: {total}")
        print("Enter any key to continue........")
        msvcrt.getch()
def view_AllExpense():
    expense=Open_file()
    if not expense:
        print("No Expense Found")
        print('Enter Any Key to Continue.......')
        msvcrt.getch()
    else:
        for i, exp in enumerate(expense, start=1):
            print(f"{i}. Id: {exp['id']} | Category: {exp['category']} |Description: {exp['description']}|Amount: {exp['amount']}|time:{exp['time']}")
        print('Enter Any Key to Continue.......')
        msvcrt.getch()
def view_CategoryExpense(expense):
    if not expense:
        print("No Expense Found")
    else:
        for i, exp in enumerate(expense, start=1):
            print(f"{i}. Id: {exp['id']} | Category: {exp['category']} |Description: {exp['description']}|Amount: {exp['amount']}|time:{exp['time']}")
def divide_by_category(category):
    expense=Open_file()
    if not expense:
        return[]
    else:
        new_expenses=[]
        for i in range(len(expense)):
            if expense[i]["category"] == category:
                new_expenses.append(expense[i])
        view_CategoryExpense(new_expenses)
def category():
    while True:
        try:
            choice=int(input("1.Food\n2.Grocery\n3.Shopping\n4.Gas\n5.Other\nEnter:"))
            if(choice not in (1,2,3,4,5)):
                print("Invalid Option")
                continue
            if choice==1:
                category="Food"
            elif choice==2:
                category="Grocery"
            elif choice==3:
                category="Shopping"
            elif choice==4:
                category="Gas"
            elif choice==5:
                category="Other"
            break
        except ValueError:
            print("Error Occurred due to Wrong Input")
    divide_by_category(category)
    print("Enter any key to continue........")
    msvcrt.getch()
def delete_expense(id):
    expense=Open_file()
    if not expense:
        print("No Expense Found")
    else:
        new_expense=[]
        found=False
        for exp in expense:
            if exp["id"]==id:
                found=True
                continue
            else:
                new_expense.append(exp)
        Close_file(new_expense)
        if found ==True:
            print("Expense Deleted Successfully")
        else:
            print("Not Found")
def delete_expense_id():
    while True:
        try:
            id=int(input("Enter Id:"))
            break
        except Exception as e:
            print(f"Error Occurred as {e}")
    delete_expense(id)
    print("Enter any key to continue........")
    msvcrt.getch()
def get_next_id():
    expense=Open_file()
    if not expense:
        return 1
    return max(exp["id"] for exp in expense) + 1
def gen_expense(category,amount,Description):
    id=get_next_id()
    expense={"id":id,"category":category,"amount":amount,"description":Description,"time":str(datetime.now())}
    total_expense=Open_file()
    total_expense.append(expense)
    Close_file(total_expense)
    print("Expense Successfully Added")
    print("Enter Any Key to Continue")
    msvcrt.getch()
def Add_Expense():
    while True:
        try:
            choice=int(input("Select Category\n1.Food\n2.Grocery\n3.Shopping\n4.Gas\n5.Other\nEnter:"))
            if(choice not in (1,2,3,4,5)):
                print("Invalid Option")
                continue
            if choice==1:
                category="Food"
            elif choice==2:
                category="Grocery"
            elif choice==3:
                category="Shopping"
            elif choice==4:
                category="Gas"
            elif choice==5:
                category="Other"
            break
        except ValueError:
            print("Error Occurred due to Wrong Input")
    while True:
        try:
            amount=float(input("Enter Amount:"))
            if amount<0:
                print("Amount Must be in Positive Numbers")
                continue
            break
        except ValueError:
            print("Error Occurred Due to Wrong Input")
    while True:
        try:
            Description=input("Enter Description:")
            break
        except Exception as e:
            print(f"Error Occurred as {e}")
    gen_expense(category,amount,Description)
while True:
    print("---------------------------------------")
    print("                Main Menu")
    print("---------------------------------------")
    while True:
        try:
            choice=int(input("1. Add Expense\n2. View All Expenses\n3. View by Category\n4. View Total\n5. Delete Expense\n6. Exit\nEnter:"))
            if(choice not in (1,2,3,4,5,6)):
                print('Invalid Choice')
                continue
            break
        except ValueError:
            print("Error Ocurred Input Valid option")
    if choice==6:
        print("Thanks For Using")
        break
    elif choice==1:
        os.system("cls")
        print("---------------------------------------")
        print("                Add Expense")
        print("---------------------------------------")
        Add_Expense()
        os.system("cls")
    elif choice==2:
        os.system("cls")
        print("---------------------------------------")
        print("                View All Expenses")
        print("---------------------------------------")
        view_AllExpense()
        os.system("cls")
    elif choice==3:
        os.system("cls")
        print("-----------------------------------------------")
        print("                View Expenses By Cateogory")
        print("-----------------------------------------------")
        category()
        os.system("cls")
    elif choice==4:
        os.system("cls")
        print("--------------------------------------------")
        print("                View Total Amount Spend")
        print("--------------------------------------------")
        view_total()
        os.system("cls")
    elif choice==5:
        os.system("cls")
        print("---------------------------------------")
        print("               Delete Expense")
        print("---------------------------------------")
        delete_expense_id()