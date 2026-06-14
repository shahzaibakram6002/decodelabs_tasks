total = 0
count = 0

print("============================")
print("      EXPENSE TRACKER       ")
print("============================")
print("Enter expense amounts below.")
print("Type 'q' to finish and see your total.\n")

while True:
    myinp = input("Expense #" + str(count + 1) + ": ")

    if myinp.lower() == "q":
        break

    try:
        expense = float(myinp)
        if expense < 0:
            print("Amount cannot be negative. Try again.\n")
            continue
        total += expense
        count += 1
        print("Added Rs." + str(round(expense, 2)) + " | Running Total: Rs." + str(round(total, 2)) + "\n")
    except ValueError:
        print("Please enter a valid number.\n")

print("============================")
print("  Transactions : " + str(count))
print("  Total Spent  : Rs." + str(round(total, 2)))
print("============================")