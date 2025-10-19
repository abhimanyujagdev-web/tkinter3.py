from tkinter import *

window = Tk()
window.title("event")
window.geometry("400x300")

def handle_keypress(event):
    print(event.char)

window.bind("<key>", handle_keypress)

def handle_click(event):
    print("\nthe button was clicked")

button = Button(text="click me or else the world will end")
button.pack()

button.bind("<button-1>", handle_click)

window.mainloop()