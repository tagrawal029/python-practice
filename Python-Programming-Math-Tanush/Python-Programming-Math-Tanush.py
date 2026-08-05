# + is addition
# - is subtraction
# * is multiplication
# / is divide
# = is equals

a = int("5")
b = int("3")

addition = a+b
subtraction = a-b
multiplication = a*b
division = a/b

print(addition)
print(subtraction)
print(multiplication)
print(division)

a = float("5")
b = float("3")

addition = a+b
subtraction = a-b
multiplication = a*b
division = a/b

print(addition)
print(subtraction)
print(multiplication)
print(division)

import math
a = math.sqrt(9)#math.sqrt = square root
b = (a**2)#star star = square
c = math.pow(a, 2)#math.pow = power
d = math.pow(a, 4)
print(a)
print(b)
print(c)
print(d)

a = int(input("Enter your first number: "))
b = int(input("Enter your second number: "))

if a == b:
    print("The two numbers are the same")
elif a > b:
    print("Your first number is bigger than your second number")
elif a < b:
    print("Your first number is smaller than your second number")
else:
    print("I do not know")
    
a = int(input("Enter your first number: "))
b = int(input("Enter your second number: "))

while a == b:
     print("They are equal")
     a = int(input("Enter your first number: "))
     b = int(input("Enter your second number: "))
     
#print("They are not the same")

while a != b:
     print("They are not the same")
     a = int(input("Enter your first number: "))
     b = int(input("Enter your second number: "))
     
     
print("They are equal")

for n in range (11):
    print(n)

for i in range(5, 11):
    print(i)

for i in range(5, 31, 6):
    print(i)

for i in range(1, 11):
    print(i)
else:
    print("I am finished")

for n in 'geography':
    print(n)

myList = ["red", "orange", "yellow", "green", "blue"]
myList_2 = ["a", "b", "c"]

print(myList)

print(myList[1])

print(myList[-1])

print(myList[2:5])

print(myList[:3])

print(myList[3:])

for i in myList_2:
    print(myList_2)

for i in myList:
    print(myList)

for i in myList_2:
    print(myList)

for i in myList:
    print(myList_2)

for i in myList_2:
    print(i)

for i in myList:
    print(i)

print(len(myList))
a = len(myList)
print(a)
print(len(myList_2))

myList.append("purple")
print(myList)




    
    


