# Import tkinter
from tkinter import *

window = Tk()
window.title("tkinter Sample window")
window.geometry("300x300")

#label
greeting = Label(text="hello user", fg="black",bg="white")

entry = Entry(fg="yellow",bg="blue",width=30)

button = Button(text="click me!",bg="black", fg="white")

greeting.pack()
entry.pack()
button.pack()

frame = Frame(master=window, relief=RAISED, borderwidth= 5)

frame.pack()

label=Label(master=frame, text="sample Frame")
label.pack()

textbox = Text(fg = "green" , bg="yellow")
textbox.pack()
window.mainloop()


