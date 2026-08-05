#These are 12 common built-in functions for Python
#Built in functions are different from modules because they do not need to be imported first

#1
#abs(absolute value) - Tells absolute value of number

print(abs(-10))
print(abs(10))

#2
#bool(boolean) - Tells true and false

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

#3
#dir(directory) - tells you all built-in functions on that particular object

dir(1)
FamilyList = ['Tanush', 'Rushil', 'Mom', 'Dad']
dir(FamilyList)

#4
#upper(upper case letters) - converts it into upper case letters

popcorn = 'I love donuts!'
print(popcorn.upper())

#5
#eval(evaluate) - takes a str and evaluates it as a Python expression

YourCalculation = input("Enter a calculation!")
result = eval(YourCalculation)
print(result)

#6
#exec(execute) - same as eval but can be used in more complicated programs and eval returns value but execute just runs it

MySmallProgram = '''print("Veggie Sandwich")
print("Grilled Cheese Sandwich")'''
exec(MySmallProgram)

#7
#open(open) - opens files as part of program + read(read) - reads file into variable

test_file = open('C:\\Users\\tanus\\AppData\\Local\\Programs\\Python\\Python38\\model_test.py')
text = test_file.read()
print(text)
test_file.close()

test_file1 = open('C:\\Users\\tanus\\AppData\\Local\\Programs\\Python\\Python38\\model_test1.py', 'w')
test_file1.write('this  is  new  file')
test_file1.close()

test_file2 = open('C:\\Users\\tanus\\AppData\\Local\\Programs\\Python\\Python38\\model_test1.py')
text2 = test_file2.read()
print(text2)


