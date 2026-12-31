try:
    students = []

    for i in range(4):
        name = input("Enter student name: ")
        status = input("Enter attendance status (Present/Absent): ")

        students.append(name + ":" + status + "\n")

    file = open("attendance.txt", "w", encoding="utf-8")
    file.writelines(students)
    file.close()

    file = open("attendance.txt", "r", encoding="utf-8")
    content = file.read()
    file.close()

    count = len(content.splitlines())
    print("\nAttendance Information:")
    print(content)

    print("Total students:", count)

except FileNotFoundError:
    print("File not found.")

except PermissionError:
    print("Permission denied.")

except OSError:
    print("An error occurred while working with the file.")
