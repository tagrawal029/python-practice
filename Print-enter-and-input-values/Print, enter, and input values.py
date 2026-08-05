Python 3.8.3rc1 (tags/v3.8.3rc1:802eb67, Apr 29 2020, 21:39:14) [MSC v.1924 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> print("hello world")
print("hello world/nits nice to be here")
SyntaxError: multiple statements found while compiling a single statement
>>> print("hello world")
hello world
>>> print("hello world/nits nice to be here")
hello world/nits nice to be here
>>> print("hello world\nits nice to be here")
hello world
its nice to be here
>>> sport = input("what is your favorite sport?")
what is your favorite sport? basketball
>>> basketball
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    basketball
NameError: name 'basketball' is not defined
>>> basketball
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    basketball
NameError: name 'basketball' is not defined
>>> ice cream = input("do you like ice cream") yes
SyntaxError: invalid syntax
>>> ice cream = input("Do you like ice cream?") Yes
SyntaxError: invalid syntax
>>> icecream = input("Do you like icecream?")
Do you like icecream? yes
>>> icecream = input("Do you like icecream?") yes
SyntaxError: invalid syntax
>>> icecream = input("Do you like icecream?")
Do you like icecream? Yes
>>> 