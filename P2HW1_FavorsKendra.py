# Kendra Favors
# 02/26/2026
# P2HW1
# Formatting width in f strings
# based on user input.
"""
Pseudocode (Program Logic):
1. Display a welcome message.
2. Ask the user to enter their total budget.
3. Ask the user to enter their travel destination.
4. Ask the user to enter the amount they will spend on gas.
5. Ask the user to enter the amount they will spend on accommodation.
6. Ask the user to enter the amount they will spend on food.
7. Add gas, accommodation, and food to get total expenses.
8. Subtract total expenses from the budget to get remaining balance.
9. Display the travel destination.
10. Display the budget, expenses, and remaining balance.
"""
# Display welcome message
print("Welcome to the Travel Budget Calculator!")
# Get user inputs
budget = float(input("Enter your budget: "))
destination = input("Enter your travel destination: ")
gas = float(input("How much will you spend on gas? "))
accommodation = float(input("How much will you spend on accommodation? "))
food = float(input("How much will you spend on food? "))
# Calculate total expenses
total_expenses = gas + accommodation + food
# Calculate remaining budget
remaining_balance = budget - total_expenses
# Display results
print("------ Travel Expenses ------")
print(f"{"Location:":<20} {destination:<10}")
print(f"{"Initial Budget:":<20} {f"${budget:,.2f}":<10}")
print(f"{"Gas:":<20} {f"${gas:.2f}":<10}")
print(f"{"Accommodation:":<20} {f"${accommodation:.2f}":<10}")
print(f"{"Food:":<20} {f"${food:.2f}":<10}")
print(f"{"Total Expenses:":<20} {f"${total_expenses:,.2f}":<10}")
print("-----------------------------")
print()
print(f"{"Remaining Balance:":<20} {f"${remaining_balance:,.2f}":<10}")