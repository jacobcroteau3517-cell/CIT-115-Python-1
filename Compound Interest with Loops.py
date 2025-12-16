def get_positive_number(prompt, allow_zero=False):
    """Prompts the user until they enter a valid positive number.
       allow_zero = True means zero is allowed (used for Goal amount)."""
    while True:
        try:
            num = float(input(prompt))

            if allow_zero:
                if num < 0:
                    print("Input Value cannot be negative.\n")
                else:
                    return num
            else:
                if num <= 0:
                    print("Input must be greater than zero.\n")
                else:
                    return num

        except ValueError:
            print("Input must be numeric.\n")

# INPUTS WITH VALIDATION

fltDeposit = get_positive_number("What is the Original Deposit (Positive Value): ")
fltInterestRatePercent = get_positive_number("What is the Interest Rate (Positve Value): ")
intMonths = int(get_positive_number("What is the Number of Months (Positve Value): "))
fltGoal = get_positive_number("What is the Goal Amount (can enter 0 but not negitave): ", allow_zero=True)


# CONVERT INTEREST RATE TO MONTHLY RATE

fltInterestRateDecimal = fltInterestRatePercent / 100
fltMonthlyRate = fltInterestRateDecimal / 12


# MONTHLY COMPOUND OUTPUT LOOP

fltBalance = fltDeposit  

for intMonthCounter in range(1, intMonths + 1):
    fltInterestForMonth = fltBalance * fltMonthlyRate
    fltBalance += fltInterestForMonth

    print(f"Month {intMonthCounter}: ${fltBalance:,.2f}")


# GOAL PREDICTION LOOP
fltGoalBalance = fltDeposit   
intGoalMonths = 0

while fltGoalBalance < fltGoal:
        fltGoalBalance += fltGoalBalance * fltMonthlyRate
        intGoalMonths += 1

print(f"It will take {intGoalMonths:,} months to reach your goal of "
          f"${fltGoal:,.2f}.")
