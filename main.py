print("My mark is " + str(90))
print(f"my mark is {90}")
print("Hello\nHow are you?")

print("my mark isss {}".format(90))
print("my mark isss {mark}".format(mark=80))
a=10
b = 20
print(f"the sum of {a} and {b} is = {a+b}")
print("the sum of {} and {} is {}".format(a,b,a+b))

list1=[10,20,30,40]
tuple1=(10,20,30,40)
dict1={'a':10,'b':20,'c':30}
set1={10,20,30,40}
print(list1)
print(list1[0])
print(list1[2])

print(list1[-2])

list1.append(45)
print(list1)

list1.insert(2,120)

print(list1)

list1.pop()
print(list1)

students=["Rahim","Karim","Habiba","Sumaiya"]

#1 Update and existing element
students[3]="Sumaiya Islam"
#2 Add a new element to the end
students.append("Taslima")

#3 Insert an element at a specific index
students.insert(2,"Rafiqul Islam")

#4.Extend list with another list
students.extend(["Tariq","Zoya"])

print(students)





