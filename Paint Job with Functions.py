import math


def getFloatInput(sPrompt):
    while True:
        try:
            sUserInput = input(sPrompt + ": ")
            fValue = float(sUserInput)

            if fValue <= 0:
                print("ERROR: Value must be greater than zero.")
                continue

            return fValue

        except ValueError:
            print("ERROR: Input must be numeric.")



# Calculation Functions

def getGallonsOfPaint(fSqFt, fFeetPerGallon):
    fGallons = math.ceil(fSqFt / fFeetPerGallon)
    return int(fGallons)
def getLaborHours(fLaborHoursPerGallon, iTotalGallons):
    return fLaborHoursPerGallon * iTotalGallons
def getLaborCost(fLaborHours, fLaborChargePerHour):
    return fLaborHours * fLaborChargePerHour
def getPaintCost(iTotalGallons, fPaintPrice):
    return iTotalGallons * fPaintPrice
def getSalesTax(sState):
    sState = sState.upper()
    if sState == "CT":
        return 0.06
    elif sState == "MA":
        return 0.0625
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return 0.0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0.0



# showCostEstimate 

def showCostEstimate(
    sLastName,
    fSqFt,
    iGallons,
    fLaborHours,
    fLaborCost,
    fPaintCost,
    fTotalTax,
    fFinalTotal
):

    # Format output
    sOutput = ""
    
    sOutput += f"Gallons Needed: {iGallons}\n"
    sOutput += f"Labor Hours: {fLaborHours:,.2f}\n"
    sOutput += f"Labor Charge: ${fLaborCost:,.2f}\n"
    sOutput += f"Paint Charge: ${fPaintCost:,.2f}\n"
    sOutput += f"Tax: ${fTotalTax:,.2f}\n"
    sOutput += f"Total cost: ${fFinalTotal:,.2f}\n"
    print(sOutput)  

 # Create output filename
    sFilename = f"{sLastName}_PaintJobOutput.txt"
 # Write to file
    with open(sFilename, "w") as file:
        file.write(sOutput)
    print(f"File: {sFilename} was created.")


def main():

 # Gather inputs using function
    fSqFt = getFloatInput("Enter wall space in square feet")
    fPaintPrice = getFloatInput("Enter paint price per gallon")
    fFeetPerGallon = getFloatInput("Enter feet per Gallon")
    fLaborHoursPerGallon = getFloatInput("How many labor hours per gallon")
    fLaborChargePerHour = getFloatInput("Labor charge per hour")

    sState = input("State job is in: ").upper()
    sLastName = input("Customer Last Name: ")

# Calculations
    iGallons = getGallonsOfPaint(fSqFt, fFeetPerGallon)
    fLaborHours = getLaborHours(fLaborHoursPerGallon, iGallons)
    fLaborCost = getLaborCost(fLaborHours, fLaborChargePerHour)
    fPaintCost = getPaintCost(iGallons, fPaintPrice)
    fTaxRate = getSalesTax(sState)

    fTotalCostBeforeTax = fLaborCost + fPaintCost
    fTotalTax = fTotalCostBeforeTax * fTaxRate
    fFinalTotal = fTotalCostBeforeTax + fTotalTax

    # Display & write file
    showCostEstimate(
        sLastName,
        fSqFt,
        iGallons,
        fLaborHours,
        fLaborCost,
        fPaintCost,
        fTotalTax,
        fFinalTotal
    )
# Run program
if __name__ == "__main__":
    main()
