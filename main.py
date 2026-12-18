name = input("Enter student name: ")
grade = float(input("Enter your grade: "))

print(f"\nStudent: {name}")
print(f"Grade: {grade}")

if grade >= 50:
    print("Result: Passed ✅")
else:
    print("Result: Failed ❌")
