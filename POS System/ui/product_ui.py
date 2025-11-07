import tkinter as tk
from tkinter import ttk, messagebox
from models.product_model import ProductModel

class ProductUI(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.product_model = ProductModel()
        self.create_widgets()
        self.load_products()

    def create_widgets(self):
        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="Name").grid(row=0, column=0)
        tk.Label(frame, text="Price").grid(row=0, column=1)
        tk.Label(frame, text="Stock").grid(row=0, column=2)

        self.name_entry = tk.Entry(frame)
        self.name_entry.grid(row=1, column=0)
        self.price_entry = tk.Entry(frame)
        self.price_entry.grid(row=1, column=1)
        self.stock_entry = tk.Entry(frame)
        self.stock_entry.grid(row=1, column=2)

        tk.Button(frame, text="Add", command=self.add_product).grid(row=1, column=3)
        tk.Button(frame, text="Update", command=self.update_product).grid(row=1, column=4)
        tk.Button(frame, text="Delete", command=self.delete_product).grid(row=1, column=5)

        self.tree = ttk.Treeview(self, columns=("ID", "Name", "Price", "Stock"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Price", text="Price")
        self.tree.heading("Stock", text="Stock")
        self.tree.pack(fill="both", expand=True, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def load_products(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for p in self.product_model.get_all_products():
            self.tree.insert("", "end", values=p)

    def on_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            self.price_entry.delete(0, tk.END)
            self.price_entry.insert(0, values[2])
            self.stock_entry.delete(0, tk.END)
            self.stock_entry.insert(0, values[3])

    def add_product(self):
        try:
            self.product_model.add_product(
                self.name_entry.get(),
                float(self.price_entry.get()),
                int(self.stock_entry.get())
            )
            self.load_products()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update_product(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showerror("Error", "Select a product first")
            return
        values = self.tree.item(selected, "values")
        try:
            self.product_model.update_product(
                values[0],
                self.name_entry.get(),
                float(self.price_entry.get()),
                int(self.stock_entry.get())
            )
            self.load_products()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_product(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showerror("Error", "Select a product first")
            return
        values = self.tree.item(selected, "values")
        self.product_model.delete_product(values[0])
        self.load_products()
