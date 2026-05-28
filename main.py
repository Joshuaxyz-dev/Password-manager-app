from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generated_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
    # RANDOM AMOUNT TO GENERATE
    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)
    # ADD TO LIST
    password_list = [random.choice(letters) for _ in range(nr_letters)]
    password_list += [random.choice(numbers) for _ in range(nr_numbers)]
    password_list += [random.choice(symbols) for _ in range(nr_symbols)]
    # SHUFFLE LIST
    random.shuffle(password_list)
    # COMBINE LIST TO SHUFFLE
    password = "".join(password_list)
    password_field.delete(0, END)
    password_field.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SEARCH BUTTON ------------------------------- #
def search_for_credentials():
    new_list = {}
    try:
        with open("password_data.json", "r") as data_file:
            read_json = json.load(data_file)
    except FileNotFoundError:
        with open("password_data.json", "w") as file_read:
            json.dump(new_list, file_read, indent= 4)
        messagebox.showwarning("error", f"No credentials found for {website_field.get()}")
    else:
        if website_field.get().title() in read_json:
            messagebox.showinfo("key", f"Email: {read_json[website_field.get().title()]["email"]}\nPassword: {read_json[website_field.get().title()]["password"]}")
        else:
            messagebox.showwarning("error", f"No credentials found for {website_field.get()}")

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    new_data = {website_field.get().title(): {"email": email_field.get(), "password": password_field.get()}}
    try:
        with open("password_data.json", "r") as file_read:
            json_data = json.load(file_read)
    except FileNotFoundError:
        with open("password_data.json", "w") as file_read:
            json.dump(new_data, file_read, indent= 4)

    else:
        json_data.update(new_data)
        with open("password_data.json", "w") as file_read:
            json.dump(json_data, file_read, indent= 4)

def clear():
    website_field.delete(0, END)
    password_field.delete(0, END)
def add_button_action():
    if len(website_field.get()) > 0 and len(password_field.get()) > 0 and len(email_field.get()) > 0:
        confirm_information_prompt = messagebox.askokcancel(message=f"Please confirm your entered credentials below:\nEmail: {email_field.get()}\nPassword: {password_field.get()}\nOk to save or click Cancel to cancel")
        if confirm_information_prompt:
            save()
            clear()
            website_field.focus()
    else:
        messagebox.showerror(title="Fill in all fields", message="Some fields are empty")

# ---------------------------- UI SETUP ------------------------------- #
# WINDOW
window = Tk()
window.config(padx=50, pady=50)
window.title("My Password Generator")

# CANVAS IMAGE
canvas = Canvas(width = 200, height=200)
canvas_image = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image= canvas_image)
canvas.grid(column=1, row=0)

# WEBSITE

# FRAME for COLUMN 1, ROW 1
website_frame = Frame(window)
website_frame.grid(row=1, column=1, columnspan=2)

# WEBSITE TEXT

website_text = Label(text="Website:")
website_text.grid(row=1, column=0)

# WEBSITE FIELD
website_field = Entry(website_frame, width=18)
website_field.grid(row=0, column=0)
website_field.focus()

# SEARCH BUTTON
search_button = Button(website_frame, text="Search", width=14, command=search_for_credentials)
search_button.grid(column=1, row=0)



# EMAIL/USERNAME

# EMAIL TEXT
email_text = Label(text="Email/Username:")
email_text.grid(row=2, column=0)

# EMAIL FIELD
email_field = Entry(width=35)
email_field.grid(row=2, column=1, columnspan=2)
email_field.insert(0, "example@example.com")


#PASSWORD TEXT
password_text = Label(text="Password:")
password_text.grid(row=3, column=0)

# FRAME for COLUMN 1, ROW 3
password_frame = Frame(window)
password_frame.grid(row=3, column=1, columnspan=2)

#PASSWORD FIELD
password_field = Entry(password_frame,width=18)
password_field.grid(row=0, column=0)

#PASSWORD BUTTON
password_button = Button(password_frame, text="Generate Password", width=14, command=generated_password)
password_button.grid(row=0, column=1)


# ADD BUTTON
add_button = Button(text="Add", width=30, command=add_button_action)
add_button.grid(row=4, column=1, columnspan=2)







window.mainloop()
