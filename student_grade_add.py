# student_grade.py

def calculate_grade(avg):
    if 90 <= avg <= 100:
        return "S"
    elif 80 <= avg < 90:
        return "A"
    elif 65 <= avg < 80:
        return "B"
    elif 50 <= avg < 65:
        return "C"
    elif 40 <= avg < 50:
        return "D"
    else:
        return "F"


# Accept student details
name = input("Enter Student Name: ")
department = input("Enter Department: ")
semester = input("Enter Semester: ")

marks1 = float(input("Enter marks for Subject 1: "))
marks2 = float(input("Enter marks for Subject 2: "))
marks3 = float(input("Enter marks for Subject 3: "))

# Calculate average
average = (marks1 + marks2 + marks3) / 3

# Get grade
grade = calculate_grade(average)

# Display result
print("\n--- Student Result ---")
print("Name:", name)
print("Department:", department)
print("Semester:", semester)
print("Average Marks:", round(average, 2))
print("Grade:", grade)