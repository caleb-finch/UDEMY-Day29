from tkinter import *

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password():
    website = entry_Website.get()
    username = entry_EmailUsername.get()
    password = entry_Password.get()
    with open("data.txt", "a") as file:
        file.write(f"\n{website} | {username} | {password}")
    clear_entries()


def clear_entries():
    entry_Website.delete(0, 'end')  
    entry_Password.delete(0, 'end')

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200)
lock_img = PhotoImage(file="logo.png")
canvas.create_image(100,100, image=lock_img)
canvas.grid(row=0,column=1)

#Labels  .grid(row=0,column=1)
label_website = Label(text= "Website:")
label_website.grid(row=1,column=0)

label_EmailUsername = Label(text="Email/Username:")
label_EmailUsername.grid(row=2, column=0)

label_Password = Label(text="Password:")
label_Password.grid(row=3,column=0)

#Entries    .grid(row=1,column=1, columnspan=2)
entry_Website = Entry(width=35,)
entry_Website.grid(row=1,column=1, columnspan=2, sticky="EW")

entry_EmailUsername = Entry(width=35)
entry_EmailUsername.grid(row=2,column=1, columnspan=2, sticky="EW")
entry_EmailUsername.insert(0,"email@hotmail.com")

entry_Password = Entry(width=33)
entry_Password.grid(row=3, column=1)

#Buttons
button_GenPassword = Button(text="Generate Password")
button_GenPassword.grid(row=3,column=2, sticky="EW")

button_Add = Button(text="Add",width=36, command=save_password)
button_Add.grid(row=4,column=1, columnspan=2, sticky="EW")

window.mainloop()