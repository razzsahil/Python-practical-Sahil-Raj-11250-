# Name: Sahil Raj
# Roll Number: 11250
# Unit: 1
# Question Number: 1.3

def letter_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"

def main():
    students = (
        (101, "Aarav", (88, 91, 84, 90)),
        (102, "Diya", (95, 93, 97, 96)),
        (103, "Kabir", (72, 78, 75, 80)),
        (104, "Meera", (61, 66, 63, 68)),
        (105, "Rohan", (45, 58, 52, 49)),
    )

    records = []
    subject_totals = [0, 0, 0, 0]
    pass_all = 0

    print("ROLL  NAME       TOTAL  PERCENTAGE  GRADE")
    print("-" * 48)
    for roll, name, marks in students:
        total = sum(marks)
        percentage = total / (len(marks) * 100) * 100
        grade = letter_grade(percentage)
        records.append((name, percentage, total))
        for index, mark in enumerate(marks):
            subject_totals[index] += mark
        if all(mark >= 40 for mark in marks):
            pass_all += 1
        print(f"{roll:<5} {name:<10} {total:<6} {percentage:>8.2f}%    {grade}")

    topper = max(records, key=lambda item: item[1])
    lowest = min(records, key=lambda item: item[1])
    averages = [total / len(students) for total in subject_totals]
    ranked_names = tuple(name for name, _, _ in sorted(records, key=lambda item: item[1], reverse=True))

    print("\nClass topper:", topper[0], f"({topper[1]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[1]:.2f}%)")
    print("Subject-wise averages:", [round(avg, 2) for avg in averages])
    print("Students passing all subjects:", pass_all)
    print("Ranked student names:", ranked_names)

if __name__ == "__main__":
    main()
