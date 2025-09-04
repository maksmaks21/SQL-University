import sqlite3

conn = sqlite3.connect('students.db')
cursor = conn.cursor()
cursor.execute("")

while True:
    print("1-show students")
    print("2-show curses")
    print("3-add curse")
    print("0-exit")

    choice = input("Enter your choice: ")
    if choice == '1':
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()
        for student in students:
            print(student)
    elif choice == '2':
        cursor.execute("SELECT * FROM curses")
        curses = cursor.fetchall()
        for curse in curses:
            print(curse)
    elif choice == '3':
        name = input("Enter curse name: ")
        duration = input("Enter curse duration: ")
        cursor.execute("INSERT INTO curses (name, duration) VALUES (?, ?)", (name, duration))
        conn.commit()
        print("Curse added successfully.")
    elif choice == '0':
        break
    else:
        print("Invalid choice. Please try again.")