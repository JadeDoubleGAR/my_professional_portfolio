from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
FONT_NAME = "Courier"


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def gen_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0,string=password)
    pyperclip.copy(password) #Copia in automatico la password in modo tale da poter fare direttamente Cntrl+V

# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_password():
    website = website_entry.get()
    email_username = email_username_entry.get()
    password = password_entry.get()
    if password == "" or website == "" or email_username == "":
        messagebox.showerror(title="Ooops", message="Please don't leave any field empty!")
    else:
        is_ok = messagebox.askokcancel(title=website,message=f"These are the details entered:\n"
                                                     f"Email: {email_username}\nPassword: {password}\n"
                                                     f"Is it ok to save?")
        if is_ok == True:
            with open("data.txt", "a") as file:
                file.write(website + " | " + email_username + " | " + password + "\n")
                website_entry.delete(0,END)
                email_username_entry.delete(0, END)
                password_entry.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

logo_img = PhotoImage(file="logo.png")
canvas = Canvas(width=200, height=200)  # width and height as the image
canvas.create_image(100,100, image=logo_img)
canvas.grid(row=0,column=1)

website_label = Label(text="Website:", font=(FONT_NAME, 10))
website_label.grid(row=1, column = 0)

website_entry = Entry(width=35)
website_entry.grid(row=1,column=1, columnspan=2)

email_username_label = Label(text="Email/Username:", font=(FONT_NAME, 10))
email_username_label.grid(row=2, column = 0)

email_username_entry = Entry(width=35)
email_username_entry.grid(row=2,column=1, columnspan=2)

password_label = Label(text="Password:", font=(FONT_NAME, 10))
password_label.grid(row=3, column = 0)

password_entry = Entry(width=21)
password_entry.grid(row=3,column=1)

generate_password_button = Button(text="Generate Password", command=gen_password)
generate_password_button.grid(row=3,column=2)

add_password_button = Button(text="Add", command=add_password, width=36)
add_password_button.grid(row=4,column=1,columnspan=2)


window.mainloop()