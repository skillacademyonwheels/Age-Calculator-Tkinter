import re
from tkinter import *
from datetime import date

### Function to calculate age
def calculate_age():
    name = name_entry.get()
    dob_str = dob_entry.get()

    ## Validate date format
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', dob_str):
        result_label.config(text="Invalid date format. Please use YYYY-MM-DD.")
        return

    try:
        dob = date.fromisoformat(dob_str)
    except ValueError:
        result_label.config(text="Invalid date. Please enter a valid date of birth.")
        return

    today = date.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

    result_label.config(text=f"{name}, you are {age} years old.")



window = Tk()
window.title("Age Calculator")
window.geometry("400x300")


label_title = Label(window, text="Age Calculator", font=("Arial", 16))
label_title.pack(side=TOP, pady=10)

name_label = Label(window, text="Enter your name:")
name_label.pack(side=TOP, pady=5)

name_entry = Entry(window)
name_entry.pack(side=TOP, pady=5)

dob_label = Label(window, text="Enter your date of birth (YYYY-MM-DD):")
dob_label.pack(side=TOP, pady=5)

dob_entry = Entry(window)
dob_entry.pack(side=TOP, pady=5)

btn_submit = Button(window, text="Calculate Age", command=calculate_age)
btn_submit.pack(side=TOP, pady=5)

result_label = Label(window, text="")
result_label.pack(side=BOTTOM, pady=5)

window.mainloop()