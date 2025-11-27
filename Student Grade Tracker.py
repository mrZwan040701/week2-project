import json

# File to store data
DATA_FILE = "grades.json"

# Load existing data if file exists
def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

# Save data to file
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Main program
def main():
    students = load_data()

    while True:
        print("\n===== STUDENT GRADE TRACKER =====")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. Calculate Average")
        print("4. View All Students")
        print("5. Save & Exit")
        
        choice = input("Enter choice: ")

        # Add new student
        if choice == "1":
            name = input("Enter student name: ")
            if name not in students:
                students[name] = []
                print(f"Student '{name}' added.")
            else:
                print("Student already exists!")

        # Add grade to a student
        elif choice == "2":
            name = input("Enter student name: ")
            if name in students:
                grade = float(input("Enter grade: "))
                students[name].append(grade)
                print("Grade added successfully.")
            else:
                print("Student not found!")

        # Calculate average grade
        elif choice == "3":
            name = input("Enter student name: ")
            if name in students and students[name]:
                avg = sum(students[name]) / len(students[name])
                print(f"{name}'s Average Grade: {avg:.2f}")
            else:
                print("No grades found for this student.")

        # View all students
        elif choice == "4":
            print("\n---- All Students & Grades ----")
            for name, grades in students.items():
                print(f"{name}: {grades}")
            print("-------------------------------")

        # Save & Exit
        elif choice == "5":
            save_data(students)
            print("Data saved. Exiting program...")
            break

        else:
            print("Invalid selection, try again!")


# Run the program
if __name__ == "__main__":
    main()
