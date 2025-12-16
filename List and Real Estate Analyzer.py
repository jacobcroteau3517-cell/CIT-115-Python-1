# Variables 
# fSales1
# fSales2
# fSales3

# Prompt for a valid float > 0 with full validation
def getFloatInput(prompt):
    while True:
        try:
            sUserInput = input(prompt)
            fValue = float(sUserInput)

            # Validate positive and non-zero
            if fValue <= 0:
                print("Input a number that is greater than 0 .")
                continue

            return fValue  # Valid

        except ValueError:
            print("Input a number that is greater than 0.")


# getMedian 
def getMedian(lstValues):
    iCount = len(lstValues)
    iMiddle = iCount // 2

    #  middle element
    if iCount % 2 == 1:
        return lstValues[iMiddle]

    # average of two middle values
    else:
        return (lstValues[iMiddle] + lstValues[iMiddle - 1]) / 2


# Main Program
def main():
    lstSales = []

    # Input loop
    while True:
        fSalesPrice = getFloatInput("Enter property sales value: ")
        lstSales.append(fSalesPrice)

        # Ask if they want to continue 
        while True:
            sMore = input("Enter another value Y or N: ")
            if sMore.lower() in ["y", "n"]:
                break
            print("Please enter Y or N.")

        if sMore.lower() == "n":
            break

    # Sort the list
    lstSales.sort()

    # Output sorted list
    for index, fValue in enumerate(lstSales, start=1):
        print(f"Property {index}: ${fValue:,.2f}")

    # Summary calculations
    fMin = lstSales[0]
    fMax = lstSales[-1]
    fTotal = sum(lstSales)
    fAverage = fTotal / len(lstSales)
    fMedian = getMedian(lstSales)
    fCommission = fTotal * 0.03

    # Output summaries
    print(f"Minimum:        ${fMin:,.2f}")
    print(f"Maximum:        ${fMax:,.2f}")
    print(f"Total:          ${fTotal:,.2f}")
    print(f"Average:        ${fAverage:,.2f}")
    print(f"Median:         ${fMedian:,.2f}")
    print(f"Commission :    ${fCommission:,.2f}")


# Run program
main()
