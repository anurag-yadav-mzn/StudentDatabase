students = {}

def add_student():
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    grade = input("Enter grade: ")

    students[roll] = {
        "name": name,
        "age": age,
        "grade": grade
    }
    print("Student added successfully!")

def view_all_students():
    if not students:
        print("No student records found.")
        return

    for roll, info in students.items():
        print(f"Roll: {roll}, Name: {info['name']}, Age: {info['age']}, Grade: {info['grade']}")

def search_student():
    roll = input("Enter roll number to search: ")
    if roll in students:
        info = students[roll]
        print(f"Roll: {roll}, Name: {info['name']}, Age: {info['age']}, Grade: {info['grade']}")
    else:
        print("Student not found.")

while True:
    print("\n1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_all_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice, try again.")

