# ---------------- STUDENT LIST ----------------
students = []

# ---------------- VALIDATION FUNCTIONS ----------------
def get_valid_roll():
    while True:
        roll = input("Enter Roll Number: ").strip()
        if roll == "":
            print("Roll number cannot be empty!")
        else:
            return roll


def get_valid_name():
    while True:
        name = input("Enter Name: ").strip()
        if name.isalpha():
            return name
        else:
            print("Name must contain only letters!")


def get_valid_phone():
    while True:
        phone = input("Enter Phone Number: ").strip()
        if phone.isdigit() and len(phone) == 10:
            return phone
        else:
            print("Enter valid 10-digit phone number!")


def get_valid_marks():
    while True:
        marks = input("Enter Marks: ").strip()
        if marks.isdigit():
            return int(marks)
        else:
            print("Marks must be a number!")


def get_valid_grade():
    while True:
        grade = input("Enter Grade (A/B/C/D/F): ").upper()
        if grade in ['A', 'B', 'C', 'D', 'F']:
            return grade
        else:
            print("Invalid grade!")


# ---------------- ADD STUDENT ----------------
def add_student():
    roll = get_valid_roll()

    for s in students:
        if s["roll"] == roll:
            print("Student already exists!")
            return

    name = get_valid_name()
    dept = input("Enter Department: ")
    phone = get_valid_phone()
    marks = get_valid_marks()
    grade = get_valid_grade()

    student = {
        "roll": roll,
        "name": name,
        "dept": dept,
        "phone": phone,
        "marks": marks,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!")


# ---------------- DISPLAY ----------------
def display_students():
    if not students:
        print("No records found!")
        return

    print("\n--- Student Records ---")
    for s in students:
        print(f"Roll: {s['roll']}, Name: {s['name']}, Dept: {s['dept']}, "
              f"Phone: {s['phone']}, Marks: {s['marks']}, Grade: {s['grade']}")


# ---------------- SEARCH ----------------
def search_student():
    roll = get_valid_roll()

    for s in students:
        if s["roll"] == roll:
            print("Record Found:")
            print(s)
            return

    print("Student not found!")


# ---------------- UPDATE ----------------
def update_student():
    roll = get_valid_roll()

    for s in students:
        if s["roll"] == roll:
            while True:
                print("\nWhat do you want to update?")
                print("1. Name")
                print("2. Department")
                print("3. Phone")
                print("4. Marks")
                print("5. Grade")
                print("6. Exit Update")

                choice = input("Enter choice: ")

                if choice == '1':
                    s["name"] = get_valid_name()
                elif choice == '2':
                    s["dept"] = input("Enter new Department: ")
                elif choice == '3':
                    s["phone"] = get_valid_phone()
                elif choice == '4':
                    s["marks"] = get_valid_marks()
                elif choice == '5':
                    s["grade"] = get_valid_grade()
                elif choice == '6':
                    break
                else:
                    print("Invalid choice!")

            print("Record updated successfully!")
            return

    print("Student not found!")


# ---------------- MENU ----------------
def main():
    while True:
        print("\n===== Student Record System =====")
        print("1. Add Student")
        print("2. Display All")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            display_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


# ---------------- RUN PROGRAM ----------------
main()
how to we study , study of the text file open,write,read,close
