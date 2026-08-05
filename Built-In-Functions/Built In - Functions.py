#These are 12 common built-in functions for Python
#Built in functions are different from modules because they do not need to be imported first

#1
print(abs(-10))
print(abs(10))

#2
print(bool(10 == 100))
print(bool(10 == 10))
print(bool(None))
print(bool(' '))
print(bool(''))
mylist = [9, 5, 6, 3, 6]
emptylist = []
print(bool(mylist))
print(bool(emptylist))
year = input("Which year were you born in?")
if not bool(year.rstrip()):
    print("You need to enter a value for your year of birth!")
