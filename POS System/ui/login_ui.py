import tkinter as tk
from tkinter import messagebox
from models.user_model import UserModel
from ui import main_ui

class LoginUI:
    def __init__(self):
        self.user_model = UserModel()
        self.root = tk.Tk()
        self.root.title("POS Login")
        self.root.geometry("300x180")

        tk.Label(self.root, text="Username:").pack(pady=5)
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()

        tk.Label(self.root, text="Role (Admin/Staff):").pack(pady=5)
        self.role_entry = tk.Entry(self.root)
        self.role_entry.pack()

        tk.Button(self.root, text="Login", command=self.login).pack(pady=20)
        self.root.mainloop()

    def login(self):
        username = self.username_entry.get().strip()
        role = self.role_entry.get().strip() or "Staff"
        user = self.user_model.get_user(username)
        if not username:
            messagebox.showerror("Error", "Please enter username")
            return
        if not user:
            self.user_model.add_user(username, role)
        self.root.destroy()
        main_ui.launch_main_app(username, role)
