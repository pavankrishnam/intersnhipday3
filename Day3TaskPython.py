fruits = ["apple", "banana", "cherry"] #Main list

fruits.append("orange") #To add 'orange' at last position (end)
print(fruits)

fruits.insert(1, "mango") #to insert 'mango' at index 1
print(fruits)

fruits.extend(["kiwi", "grape"]) #Extend list to include 'kiwi,'grape' at end
print(fruits)




nums = [10, 20, 30, 40, 50]

nums[2] = 300
print(nums)

nums[1:4] = [200, 3000, 400]
print(nums)




list1 = [1, 2, 3]

list1.insert(1, 100)
print(list1)

list1.append(999)
print(list1)




list2 = [10, 20, 30, 40, 50]

list2.append(60)
print(list2)

list2.insert(0, 5)
print(list2)

list2.extend([70, 80, 90])
print(list2)




list3 = [42, 3.14, "Hello", True]

list3[0] = 2.718
print(list3)

list3.append(1000)
print(list3)

list3.insert(1, False)
print(list3)

list3[0] = 5
del list3[1]
print(list3)




animallist = ["Cat", "Dog", "Lion", "Tiger", "Rabbit", "Monkey"]

print(animallist[2:3])
print(animallist[-1:-3:-1])
print(animallist[3:0:-1])
print(animallist[::3])
print(animallist[3::-3])
print(animallist[-1:-5:-3])
print(animallist[4::-2])
print(animallist[::-1])




l1 = [50, "apple", True, "car", 40.5]

print(len(l1))

l1[2] = False
print(l1)

l1[1:3] = ["kiwi", "boat", 20]
print(l1)

l1[0] = 5000
print(l1)

l1.remove(5000)
print(l1)

l1.pop(1)
print(l1)

del l1[-1]
print(l1)

l1.append(100)
print(l1)

l1.insert(0, "banana")
print(l1)

l1.insert(3, 30.5)
print(l1)

l1.clear()
print(l1)




list5 = [50, -1, 2, 100, -6, -3, 67, 79, -55]

list5.reverse()
print(list5)

list5.sort()
print(list5)

list5.sort(reverse=True)
print(list5)
