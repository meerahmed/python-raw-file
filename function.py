def calculation(a,b,c):
    result  = (a*b*(c+a))
    print(f"The result is: {result}" )

def cal():
    a = int(input("Enter the value of a: "))
    b = int(input("Enter the value of b: "))
    c = int(input("Enter the value of c: "))
    calculation(a,b,c)

#Function call for calcualtion
#cal()


students=  [
    {
        "name": "John Doe",
        "roll_number": 1,
        "department" : "Computer Science"
    },
    {
        "name": "John smith",
        "roll_number": 2,
        "department" : "Computer Science"
    },
    {
        "name": "John Milton",
        "roll_number": 3,
        "department" : "Computer Science"
    }
]


def get_student_details(students):
    for student in students:
        print("-"*40)
        print(f"Name: {student['name']}")
        print(f"roll_number: {student['roll_number']}")
        print(f"department: {student['department']}")
        print("-"*40)

print("="*45)
print("Student Details")
print("="*45)
get_student_details(students)
