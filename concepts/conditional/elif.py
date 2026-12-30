grade = int(input("grade: "))

if grade <= 20 and grade < 0:
    if grade >= 17:
        print("Excellent")
    elif grade >= 14:
        print("Good")
    elif grade >= 10:
        print("Passed")
    else:
        print("Failed")
else:
    print("Must be between 0 and 20")
