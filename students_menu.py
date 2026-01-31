import tkinter as tk
from tkinter import Menu

students = ["Matilda", "Jerry", "Tom", "Mili", "Tony"]

def show_students():
    print(students)

def add_students():
    global students
    add_student = input("What is the Student Name? ")
    students.append(add_student)
    print("Successfully added")



window = tk.Tk()
window.geometry("400x300")
window.configure(bg = "black")
window.title("Student Menus")


menu_bar = Menu(window)
window.configure(menu = menu_bar)

student_menu = Menu(menu_bar)
menu_bar.add_cascade(label = "Students", menu = student_menu)

student_menu.add_command(label = "Show Students", command = show_students)
student_menu.add_command(label = "Add Students", command = add_students)



window.mainloop()