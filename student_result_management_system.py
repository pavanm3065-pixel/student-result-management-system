name = input("enter your first name: ").strip().title()
last = input("enter your last name: ").strip().title()
studentid = input("enter your student id: ")
eng = float(input("enter your english marks: "))
math = float(input("enter your maths marks: "))
sci = float(input("enter your science marks: "))
phy = float(input("enter your physics marks: "))
bio = float(input("enter your biology marks: "))

if 0 <= eng <= 100 and 0 <= math <= 100 and 0 <= sci <= 100 and 0 <= phy <= 100 and 0 <= bio <= 100:
    total = eng + math + sci + phy + bio
    percentage = (total / 500) * 100

    print("----- STUDENT INFORMATION -----")
    print(f"Student name: {name} {last}")
    print(f"Student ID: {studentid}")

    print("----- SUBJECT-WISE MARKS -----")
    print(f"English marks: {eng}")
    print(f"Maths marks: {math}")
    print(f"Science marks: {sci}")
    print(f"Physics marks: {phy}")
    print(f"Biology marks: {bio}")

    print("----- ACADEMIC SUMMARY -----")
    print(f"Total: {total}")
    print(f"Percentage: {percentage:.2f}%")

    print("----- FINAL RESULT -----")
    if eng >= 35 and math >= 35 and sci >= 35 and phy >= 35 and bio >= 35:
        print("PASS")
        if percentage >= 90:
            print("Grade: A+")
        elif percentage >= 80:
            print("Grade: A")
        elif percentage >= 70:
            print("Grade: B")
        elif percentage >= 60:
            print("Grade: C")
        elif percentage >= 50:
            print("Grade: D")
        else:
            print("Grade: F")
    else:
        print("FAIL")
        print("Grade: F")
else:
    print("Invalid marks: each subject must be between 0 and 100")
