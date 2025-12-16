#Weight = Earth Weight * Surface Gravity Factor:

fMERCURY_GRAVITY=0.38
fVENUS_GRAVITY=0.91
fMOON_GRAVITY=0.165
fMARS_GRAVITY=0.38
fJUPITER_GRAVITY=2.34
fSATURN_GRAVITY=0.93
fURANUS_GRAVITY=0.92
fNEPTUNE_GRAVITY=1.12
fPLUTO_GRAVITY=0.066

#Input Name + Weight:

sName=input("What is your Name:")
 
fWeight=float(input("What is your weight:"))

#Print text saying what calculations are on different planets:

print=input("{} here are your weights on our Solar System's planets:".format(sName))

#Calculations for weight on Mercury:
sWeight=fWeight*fMERCURY_GRAVITY

print=input("{}'s weight on Mercury is:    ".format(sName)+format(sWeight,'10.2f'))
#Calculations for weight on Venus:
sWeight=fWeight*fVENUS_GRAVITY

print=input("{}'s weight on Venus is:      ".format(sName)+format(sWeight,'10.2f'))
#Calculations for the Moon:
sWeight=fWeight*fMOON_GRAVITY

print=input("{}'s weight on the Moon is:   ".format(sName)+format(sWeight,'10.2f'))
#Calculations for Mars:
sWeight=fWeight*fMARS_GRAVITY

print=input("{}'s weight on Mars is:       ".format(sName)+format(sWeight,'10.2f'))
#calculations for Jupiter:
sWeight=fWeight*fJUPITER_GRAVITY

print=input("{}'s weight on Jupiter is:    ".format(sName)+format(sWeight,'10.2f'))
#Calculations for Saturn
sWeight=fWeight*fSATURN_GRAVITY

print=input("{}'s weight on Saturn is:     ".format(sName)+format(sWeight,'10.2f'))
#Calculations for Uranus
sWeight=fWeight*fURANUS_GRAVITY

print=input("{}'s weight on Uranus is:     ".format(sName)+format(sWeight,'10.2f'))
#Calculations for Neptune
sWeight=fWeight*fNEPTUNE_GRAVITY

print=input("{}'s weight on Neptune is:    ".format(sName)+format(sWeight,'10.2f'))
#Calulations for Pluto
sWeight=fWeight*fPLUTO_GRAVITY
print=input("{}'s weight on Pluto is:      ".format(sName)+format(sWeight,'10.2f'))

