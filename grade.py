name = input("Enter the Student name:")
java = int(input("Enter the java mark:"))
python = int(input("Enter the python mark:"))
maths = int(input("Enter the maths mark:"))
if (java < 0 or java > 100 or python < 0 or python > 100 or maths < 0 or maths > 100):
    print("Invalid marks, - Students have Invalid marks")
else:
    Total = java + python +maths
    Average = Total/3
    print("Student name:" + name)
    print("Total:" + str(Total))
    print("Average:" + str(Average))
if Average >= 90:
    print("Grade A")
elif Average >= 80:
    print("Grade B")
elif Average >= 70:
    print("Grade C")
elif Average >= 60:
    print("Grade D")
else:
    print("Grade F")
if java < 35 or python < 35 or maths < 35:
    print("Fail")
else:
    print("pass")

