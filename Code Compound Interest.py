#FV=PV(1+R/m)**mt

#Receiving Info
sPrincipalInvestment=input("Enter the starting principal: ")
sInterestRate=input("Enter the annual interest rate: ")
sCompounding=input("How many times per year is the interest compounded? ")
sNumberPeriods=input("For how many years will the account earn interest? ")


#Named Constants
n_PV= float(sPrincipalInvestment)
n_R= float(sInterestRate) / 100
n_M= int(sCompounding)
n_T= float(sNumberPeriods)


#Caluclations for nFv(Final Value)
nFv= n_PV*(1 + n_R /n_M)**(n_M * n_T)

#Display Final Value
print(f"At the end of {n_T} years you will have ${nFv:,.2f} ")
