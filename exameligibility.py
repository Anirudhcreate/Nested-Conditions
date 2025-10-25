mc=(input("Medical Cause (Y or N):"))
if mc=="N":
    a=int(input("Enter the student's attendance rate: "))
    if a>=75:
        print("The student is eligible for the exam.")
    else:
        print("The student is not eligible for the exam.")
else:
    print("The student is eligible for the exam.")