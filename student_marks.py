maths = float(input("Enter marks in Mathematics: "))
python = float(input("Enter marks in Python: "))
chemistry = float(input("Enter marks in Chemistry: "))

total = maths + python + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print(f"Total marks: {total}")
print(f"Average marks: {average:.2f}")
print(f"Grade: {grade}")