marks = float(input("Enter your marks: "))

if 0<= marks <= 100:
    if marks >= 80:
        print("Grade A")
    elif marks >= 60:
        print("Grade B")
    elif marks >= 40:
        print("Grade C")
else:
    print("Invalid")