import tkinter as tk
from tkinter import messagebox

root= tk.Tk()
root.title("Login App")
root.geometry("500x400")
root.resizable(True,True)
root.configure(bg="lightgreen")
frame_form=tk.Frame(root,bg="darkgreen",padx=20,pady=20)
frame_form.pack(fill=tk.X)
label_username=tk.Label(frame_form,text="Username:",bg="darkgreen",fg="white",font=("Arial",14))
label_username.grid(row=0,column=0,pady=10)
entry_username=tk.Entry(frame_form,font=("Arial",14))
entry_username.grid(row=0,column=1,pady=10)
lable_password=tk.Label(frame_form,text="Password:",bg="darkgreen",fg="white",font=("Arial",14))
lable_password.grid(row=1,column=0,pady=10) 
entry_password=tk.Entry(frame_form,font=("Arial",14),show="*")
entry_password.grid(row=1,column=1,pady=10)
label_email=tk.Label(frame_form,text="Email:",bg="darkgreen",fg="white",font=("Arial",14))
label_email.grid(row=2,column=0,pady=10)
entry_email=tk.Entry(frame_form,font=("Arial",14))
entry_email.grid(row=2,column=1,pady=10)
def create_account():
    username=entry_username.get()
    password=entry_password.get()
    email=entry_email.get()
    if username and password and email:
        messagebox.showinfo("Account Created",f"Account for {username} created successfully!")
    else:
        messagebox.showwarning("Input Error","Please fill all fields.")
button_login=tk.Button(frame_form,text="Login",font=("Arial",14),bg="white",fg="darkgreen",command=create_account)
button_login.grid(row=3,columnspan=2,pady=20)

root.mainloop()