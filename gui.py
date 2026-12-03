from tkinter import*

def click():
  print("Hello")

def submit():
  username=entry.get()
  print(username)
window = Tk() #Instantiate an instance of a window

window.geometry("500x500")
window.title("Inventory V1")
window.config(background="#ccc2c2")
#icon = PhotoImage(file='inventory_logo.jpg')
#window.iconphoto(True,icon)
label=Label(window, 
            text="Inventory app V1",
            fg="blue", 
            bg="#ccc2c2",
            relief=RAISED,
            bd=5,
            padx=2,
            pady=2)
label.place(x=200,y=10)

button=Button(window,text='Click me')
button.config(command=click)
button.config(activebackground="#FF0000")
button.pack()
button.place(x=225, y=50)

entry=Entry()
entry.insert(0,"Input")
entry.place(x=200, y=100)
submit=Button(window,text="submit", command=submit)
submit.place(x=225, y=150)

window.mainloop()