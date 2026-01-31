from tkinter import *

window = Tk()
window.title("Sample")
window.geometry("800x600")

greeting = Label(text="Hello", fg="black", bg="white")
button = Button(text="Click me" ,bg="black", fg="white")
entry = Entry(fg="yellow", bg="blue", width="50")

greeting.pack()
button.pack()
entry.pack()

frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()
label = Label(master=frame, text="frame")
label.pack()

textbox = Text(fg = "green", bg="yellow")
textbox.pack()

window.mainloop()