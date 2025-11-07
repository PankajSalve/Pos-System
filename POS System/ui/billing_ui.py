import tkinter as tk
from tkinter import ttk, messagebox
from models.product_model import ProductModel
from models.sale_model import SaleModel

class BillingUI(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.product_model = ProductModel()
        self.sale_model = SaleModel()
        self.cart = {}
        self.create_ui()
        self.load_products()

    def create_ui(self):
        # Left: Products List
        self.left_frame = tk.Frame(self)
        self.left_frame.pack(side="left", fill="both", expand=True)

        tk.Label(self.left_frame, text="Products", font=("Arial", 16)).pack(pady=5)
        self.tree_products = ttk.Treeview(self.left_frame, columns=("ID","Name","Price"), show="headings")
        for col in ("ID","Name","Price"):
            self.tree_products.heading(col, text=col)
        self.tree_products.pack(fill="both", expand=True, padx=5)
        self.tree_products.bind("<Double-1>", self.add_to_cart)

        # Right: Cart
        self.right_frame = tk.Frame(self)
        self.right_frame.pack(side="right", fill="both", expand=True)

        tk.Label(self.right_frame, text="Cart", font=("Arial", 16)).pack(pady=5)
        self.tree_cart = ttk.Treeview(self.right_frame, columns=("ID","Name","Price","Qty","Total"), show="headings")
        for col in ("ID","Name","Price","Qty","Total"):
            self.tree_cart.heading(col, text=col)
        self.tree_cart.pack(fill="both", expand=True, padx=5)
        self.tree_cart.bind("<Double-1>", self.remove_from_cart)

        # Bottom totals
        totals_frame = tk.Frame(self.right_frame)
        totals_frame.pack(fill="x", pady=10)

        self.subtotal_var = tk.StringVar(value="0.00")
        self.tax_var = tk.StringVar(value="0.00")
        self.total_var = tk.StringVar(value="0.00")

        tk.Label(totals_frame, text="Subtotal:").grid(row=0,column=0)
        tk.Label(totals_frame, textvariable=self.subtotal_var).grid(row=0,column=1)
        tk.Label(totals_frame, text="Tax 10%:").grid(row=1,column=0)
        tk.Label(totals_frame, textvariable=self.tax_var).grid(row=1,column=1)
        tk.Label(totals_frame, text="Total:").grid(row=2,column=0)
        tk.Label(totals_frame, textvariable=self.total_var).grid(row=2,column=1)

        tk.Button(self.right_frame, text="Checkout", bg="green", fg="white", font=("Arial",14), command=self.checkout).pack(pady=10, fill="x")

    def load_products(self):
        for i in self.tree_products.get_children():
            self.tree_products.delete(i)
        for p in self.product_model.get_all_products():
            self.tree_products.insert("", "end", values=(p[0], p[1], f"{p[2]:.2f}"))

    def add_to_cart(self, event):
        selected = self.tree_products.focus()
        if not selected:
            return
        values = self.tree_products.item(selected, "values")
        product_id, name, price = values[0], values[1], float(values[2])
        if product_id in self.cart:
            self.cart[product_id]['qty'] += 1
        else:
            self.cart[product_id] = {'name':name, 'price':price, 'qty':1}
        self.update_cart()

    def remove_from_cart(self, event):
        selected = self.tree_cart.focus()
        if not selected:
            return
        values = self.tree_cart.item(selected, "values")
        product_id = values[0]
        del self.cart[product_id]
        self.update_cart()

    def update_cart(self):
        for i in self.tree_cart.get_children():
            self.tree_cart.delete(i)
        subtotal = 0
        for pid, item in self.cart.items():
            total = item['price']*item['qty']
            subtotal += total
            self.tree_cart.insert("", "end", values=(pid, item['name'], f"{item['price']:.2f}", item['qty'], f"{total:.2f}"))
        tax = subtotal*0.1
        total_amount = subtotal + tax
        self.subtotal_var.set(f"{subtotal:.2f}")
        self.tax_var.set(f"{tax:.2f}")
        self.total_var.set(f"{total_amount:.2f}")

    def checkout(self):
        if not self.cart:
            messagebox.showerror("Error", "Cart is empty")
            return
        sale_id = self.sale_model.create_sale(float(self.total_var.get()), self.cart)
        messagebox.showinfo("Success", f"Sale {sale_id} completed!")
        self.cart.clear()
        self.update_cart()
        self.load_products()
