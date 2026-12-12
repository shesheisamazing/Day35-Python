from tkinter import *
from datetime import date
window = Tk()
window.title("Getting started with widgets.")
window.geometry("400x300")
lbl1 = Label(text = "Hey there!", fg = "white", bg = "#072f5f", height = 1, width= 300)
lbl2 = Label(text = "Full name: ", bg = "#3895d3")
# for creating a single line textbox
name_entry = Entry() 
# creating multi-line textbox
text_box = Text(height = 3) 
def display():
    # will get data from single line textbox & will store it inside name variable
    name = name_entry.get() 
    global message 
    message = "Welcome to the application! \n Today´s date is "
    greet = "Hello " + name + "\n"
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())
button1 = Button(text = "Begin", command = display, height = 1, bg = "#1261a0", fg = "white")
lbl1.pack()
lbl2.pack()
name_entry.pack()
text_box.pack()
button1.pack()
window.mainloop()