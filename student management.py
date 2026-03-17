student={}
def add_student(name,marks):
    student[name]=marks
    print("Student added")
def display_students():
    for name,marks in student.items():
        print(name,":",marks)
add_student("Selva",85)
add_student("Anaita",90)
display_students()