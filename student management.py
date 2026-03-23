student={}
def add_student(name,marks):
    student[name]=marks
    print("Student added")
def display_students():
    for name,marks in student.items():
        print(name,":",marks)
add_student("Siva",85)
add_student("Prakash",90)
display_students()
