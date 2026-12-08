
print("================================")
print("     STUDENT GRADE MANAGER")
print("================================")

# Store student details
students = []


# Function to calculate student grade
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Function to add a student
def add_student():

    name = input("Enter student name: ").strip()

    if name == "":
        print("Student name cannot be empty!")
        return

    while True:
        try:
            mark = int(input("Enter student mark: "))

            if mark >= 0 and mark <= 100:
                break
            else:
                print("Mark must be between 0 and 100!")

        except ValueError:
            print("Please enter numbers only!")

    student = {
        "name": name,
        "mark": mark
    }

    students.append(student)

    print("Student added successfully!")


# Function to display student results
def show_results():

    if len(students) == 0:
        print("No students added yet!")
        return

    print("\n-----------------------------------")
    print("Name             Mark       Grade")
    print("-----------------------------------")

    total = 0

    highest = students[0]["mark"]
    lowest = students[0]["mark"]

    for student in students:

        name = student["name"]
        mark = student["mark"]

        grade = get_grade(mark)

        print(name, "          ", mark, "         ", grade)

        total = total + mark

        if mark > highest:
            highest = mark

        if mark < lowest:
            lowest = mark

    average = total / len(students)

    print("-----------------------------------")
    print("Class Average:", round(average, 2))
    print("Highest Mark:", highest)
    print("Lowest Mark:", lowest)


# Main menu
while True:

    print("\n========== MAIN MENU ==========")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Thank you for using Student Grade Manager!")
        break

    else:
        print("Invalid choice! Please try again.")
