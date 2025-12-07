print("Student Database System")

students = {}
print("Enter 1 for adding new student.")
print("Enter 2 for assigning new course(s) to a student.")
print("Enter 3 for printing data.")
print("Enter 4 for names list.")
print("Enter 5 to delete a student.")
num = int(input("Enter: "))
names_list=[]
#ADD_NEW_STUDENT
if(num==1):
    new_id = int(input("Enter id: "))
    new_name = input("Enter name: ")
    new_age = int(input("Enter age: "))
    new_courses = input("Enter courses with space between each: ")
    new_course = set(new_courses.split())
    new_dobs = input("Enter D.O.B (in the format dd/mm/yyyy): ")
    new_dob = tuple(new_dobs.split("/"))
    students[new_id] = {
        "name" : new_name,
        "age" : new_age,
        "courses" : new_course,
        "dob" : new_dob
    }
    names_list.append(new_name)
#ASSIGN_COURSE_TO_STUDENT
if(num==2):
    assign_id = int(input("Enter student id: "))
    if assign_id not in students:
        print("ID NOT FOUND!")
    else:
        courses_to_be_added = input("Enter course: ")
        students[assign_id]["courses"].add(courses_to_be_added)
#PRINT_DATA
if(num==3):
    for key,value in students.items():
        print("Student_ID: ",key)
        for key2,value2 in value.items():
            print(key2,value2)
#LIST_STUDENT_NAMES
if(num==4):
    for names in names_list:
        print(names)
#DELETE A STUDENT
if(num==5):
    del_id = int(input("Enter student_id: "))
    if del_id in students:
        del students[del_id]
        print("Deleted...")
    else:
        print("ID Not found!")         