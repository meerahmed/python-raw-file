#1. List : Store student Names
students = ["Rahim Ali","Namira Sultana", "Sultana Afroz"]


#for x in range(numberOfStudent):
#    student_details.
5

#2.Tuple: Store fixed information of student
student_info = ("S101","Rahim",85)

#3. Dictionany : Store student details

keys = ["name", "age", "city"]

student_details = {
    "name": "Rahim Ali",
    "department": "CSE",
    "marks": 85
    }



#4. Set : Store unique departments
departments = {"CSE", "EEE","MBA", "AT"}

#5. Function : Create a function for display student information

def display_student():
    print("\n Student Information")
    print("Student List:", students)
    print("Deparment List:", departments)
    print("Deparment List:", departments)
    print("Student Id: ", student_info[0])
    print("Student Name: ", student_details.get("name","Data not found"))
    print("Student Department: ", student_details.get("department","Data not found"))
    print("Student Marks", student_details.get("marks","Data not found"))

def inputStudentInfo():
    for i in range(numberOfStudent):
        for k in range(keys.__len__):
           .keys[k] = str(input(f"Enter the student {keys[k]}: "))


# Call the function

display_student()

numberOfStudent = int(input("Enter the value of student"))
inputStudentInfo()

