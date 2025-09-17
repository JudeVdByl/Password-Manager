import tkinter as tk
from tkinter import messagebox
import random
import pyperclip



window= tk.Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

tk_image = tk.PhotoImage(file="logo.png")
img_width = tk_image.width()
img_height = tk_image.height()

canvas_width = img_width + 40
canvas_height = img_height + 40

canvas = tk.Canvas(window, width=canvas_width, height=canvas_height)
canvas.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

canvas.create_image(canvas_width // 2, canvas_height // 2, image=tk_image, anchor="center")
canvas.image = tk_image

#functions

def password_create():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
               'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
               'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N',
               'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)
    password_entry.delete(0, tk.END)
    password_list = []

    for char in range(nr_letters):
        password_list.append(random.choice(letters))

    for char in range(nr_symbols):
        password_list.append(random.choice(symbols))

    for char in range(nr_numbers):
        password_list.append(random.choice(numbers))

    random.shuffle(password_list)
    password = "".join(password_list)
    password_entry.insert(0, f"{password}")
    pyperclip.copy(password)

def save_to_file():
    website = website_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get().strip()

    if not website or not email or not password:
        messagebox.showerror("Error", "Please enter details into all fields")
        return False

    is_ok = messagebox.askokcancel(
        title=website,
        message=f"These are the details you entered:\n Email: {email}\n Password: {password}\n Do you wish to save?"
    )
    if not is_ok:
        return False

    with open("credentials.txt", "a", encoding="utf-8") as file:
        file.write(f"{website} | {email} | {password}\n")
    return True

def delete_line():
    website_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

def combined_save_and_delete_line():
    if save_to_file():
        delete_line()


#Labels
website_label = tk.Label(window, text="Website:")
website_label.grid(row=1, column=0, pady=0)

email_label = tk.Label(window, text="Email/Username:")
email_label.grid(row=2, column=0, pady=0)

password_label = tk.Label(window, text="Password:")
password_label.grid(row=3, column=0, pady=0)

#Entry Fields;''
website_entry = tk.Entry(window,width=38)
website_entry.grid(row=1, column=1, padx=(6,4), pady=4, columnspan=2)
website_entry.focus()

email_entry = tk.Entry(window,width=38)
email_entry.grid(row=2, column=1, padx=(6,4), pady=4, columnspan=2)
email_entry.insert(0, "@gmail.com")

password_entry = tk.Entry(window, width=20)
password_entry.grid(row=3, column=1, padx=(6,4), pady=4, columnspan=1)


#Buttons
password_generate_button = tk.Button(window, text="Generate Password", command=password_create)
password_generate_button.grid(row=3, column=2, pady=2, padx=(0,8))

add_button = tk.Button(window, text="Add", command=combined_save_and_delete_line)
add_button.grid(row=4, column=0, padx=4, pady=4, columnspan=3, sticky="we")


window.mainloop()