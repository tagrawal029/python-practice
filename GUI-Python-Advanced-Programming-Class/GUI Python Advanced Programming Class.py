import tkinter as tk
from tkinter import ttk

# Create the application window
window = tk.Tk()
# Create the user interface
my_label = ttk.Label(window, text="Hello World!")
my_label.grid(row=1, column=1)




from tkinter import messagebox

messagebox.showinfo("Information","Informative message")
messagebox.showerror("Error", "Error message")
messagebox.showwarning("Warning","Warning message")


from tkinter import messagebox
answer = messagebox.askokcancel("Question","Do you want to open this file?")
answer = messagebox.askretrycancel("Question", "Do you want to try that again?")
answer = messagebox.askyesno("Question","Do you like Python?")
answer = messagebox.askyesnocancel("Question", "Continue playing?")

import tkinter as tk
from tkinter import simpledialog
application_window = tk.Tk()
answer = simpledialog.askstring("Input", "What is your first name?", parent=application_window)
if answer is not None:
    print("Your first name is ", answer)
else:
    print("You don't have a first name?")
answer = simpledialog.askinteger("Input", "What is your age?", parent=application_window,minvalue=0, maxvalue=100)
if answer is not None:
    print("Your age is ", answer)
else:
    print("You don't have an age?")
answer = simpledialog.askfloat("Input", "What is your salary?",parent=application_window, minvalue=0.0, maxvalue=100000.0)
if answer is not None:
    print("Your salary is ", answer)
else:
    print("You don't have a salary?")

import tkinter as tk
from tkinter import filedialog
import os
application_window = tk.Tk()
# Build a list of tuples for each file type the file dialog should display
my_filetypes = [('all files', '.*'), ('text files', '.txt')]
# Ask the user to select a folder.
answer = filedialog.askdirectory(parent=application_window,initialdir=os.getcwd(),title="Please select a folder:")
print(answer)
# Ask the user to select a single file name for saving.
answer = filedialog.asksaveasfilename(parent=application_window,initialdir=os.getcwd(), title="Please select a file name for saving:",filetypes=my_filetypes)
print(answer)

import tkinter as tk
from tkinter import ttk
application_window = tk.Tk()
cmd_button = tk.Button(application_window, text="Example")
# or
cmd_button = ttk.Button(application_window, text="Example")

# Start the GUI event loop
window.mainloop()
