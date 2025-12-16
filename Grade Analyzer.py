#Named Constants:
A_PLUS_MIN= 97.0 
A_MIN= 94.0 
A_MINUS_MIN= 90.0 
B_PLUS_MIN= 87.0 
B_MIN= 84.0 
B_MINUS_MIN= 80.0 
C_PLUS_MIN= 77.0 
C_MIN= 74.0 
C_MINUS_MIN= 70.0 
D_PLUS_MIN= 67.0 
D_MIN= 64.0 
D_MINUS_MIN= 60.0 

#Getting the name of person we are calculating:
sName=input("Name of person that we are calulating the grades for: ")

#Getting test scores:
iTest1=int(input("Test 1: ")) 
iTest2=int(input("Test 2: "))
iTest3=int(input("Test 3: "))
iTest4=int(input("Test 4: "))

#Making sure no Negatives
if iTest1 < 0 or iTest2 < 0 or iTest3 < 0 or iTest4 < 0:
    print('Test scores must be greater than 0.')
    exit()

#Asking to drop lowest grade or not
sDropLowest= input("Drop the lowest grade? (Y/N): ")
if sDropLowest not in ["Y", "N"]:
    print("Do you wish to Drop the Lowest Grade Y or n? ")
    exit()
    
# Compute average based on drop lowest choice
if sDropLowest == "Y":
    # Use if/elif/else to find and drop lowest
    if iTest1 <= iTest2 and iTest1 <= iTest3 and iTest1 <= iTest4:
        fAverage = (iTest2 + iTest3 + iTest4) / 3
    elif iTest2 <= iTest1 and iTest2 <= iTest3 and iTest2 <= iTest4:
        fAverage = (iTest1 + iTest3 + iTest4) / 3
    elif iTest3 <= iTest1 and iTest3 <= iTest2 and iTest3 <= iTest4:
        fAverage = (iTest1 + iTest2 + iTest4) / 3
    else:
        fAverage = (iTest1 + iTest2 + iTest3) / 3
else:
    fAverage = (iTest1 + iTest2 + iTest3 + iTest4) / 4

# Determine letter grade
if fAverage >= A_PLUS_MIN:
    sLetterGrade = "A+"
elif fAverage >= A_MIN:
    sLetterGrade = "A"
elif fAverage >= A_MINUS_MIN:
    sLetterGrade = "A-"
elif fAverage >= B_PLUS_MIN:
    sLetterGrade = "B+"
elif fAverage >= B_MIN:
    sLetterGrade = "B"
elif fAverage >= B_MINUS_MIN:
    sLetterGrade = "B-"
elif fAverage >= C_PLUS_MIN:
    sLetterGrade = "C+"
elif fAverage >= C_MIN:
    sLetterGrade = "C"
elif fAverage >= C_MINUS_MIN:
    sLetterGrade = "C-"
elif fAverage >= D_PLUS_MIN:
    sLetterGrade = "D+"
elif fAverage >= D_MIN:
    sLetterGrade = "D"
elif fAverage >= D_MINUS_MIN:
    sLetterGrade = "D-"
else:
    sLetterGrade = "F"

# Display results
print (sName, "test average is: {:.1f}".format(fAverage))
print("Letter Grade for test is:", sLetterGrade)

