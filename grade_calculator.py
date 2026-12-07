def calculate_grade(marks):
    average = sum(marks) / len(marks)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "F"

    return average, grade


def main():
    print("===== STUDENT GRADE CALCULATOR =====")

    name = input("Enter student name: ")

    subjects = ["Python", "Java", "Database", "Mathematics", "Computer Networks"]
    marks = []

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks for {subject} (0-100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    average, grade = calculate_grade(marks)

    print("\n========== RESULT ==========")
    print("Student:", name)
    print("Total Marks:", sum(marks), "/ 500")
    print("Average:", round(average, 2), "%")
    print("Grade:", grade)

    if average >= 40:
        print("Result: PASS")
    else:
        print("Result: FAIL")

    print("============================")


if __name__ == "__main__":
    main()