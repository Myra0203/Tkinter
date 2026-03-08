from tkinter import * 

window = Tk() 
window.geometry ("1000x1000")
window.configure(bg="dark red")

heading = Label(window, text="Welcome to Pizza Hut", bg="dark red", fg="light yellow", font=("Arial",30)) 
heading.place(x=300,y=100)



window.mainloop() 