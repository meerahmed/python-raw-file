list1=[10,12,25,36]
list1.extend([2,3,5])
print(list1)

list1.reverse()
print(list1)
list2=[5, 3, 2, 36, 25, 12, 10]
list2.sort()
print(list2)

list2Copy = list2.copy()
print(list2Copy)
# Replace the content of index 1, to 2
list2Copy[1:4] = [20,30]
print(list2Copy)

# Blank the content of index 1
list2Copy[1:] = []
print(list2Copy)


list2Copy = list2.copy()
list2Copy[:4] = [20,25,30,50,60]
print(list2Copy)



listNew = [100, 25, 200, 50, 300, 12, 400, 36,960]
listNew[1::2] = [10,20,30,40]
print(listNew)
listNewOne = [100, 25, 200, 50, 300, 12, 400, 36,960]
print(listNewOne[::2])


list2=[5, 3, 2, 4]
list2[::2] = [100,200]
print(list2)