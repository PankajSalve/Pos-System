import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from models.sale_model import SaleModel
import csv

class ReportUI(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.sale_model = SaleModel()
        self.create_widgets()

    def create_widgets(self):
        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="Start Date (YYYY-MM-DD)").grid(row=0, column=0)
        tk.Label(frame, text="End Date (YYYY-MM-DD)").grid(row=1, column=0)
        self.start_entry = tk.Entry(frame)
        self.start_entry.grid(row=0, column=1)
        self.end_entry = tk.Entry(frame)
        self.end_entry.grid(row=1, column=1)

        tk.Button(frame, text="Generate Report", command=self.generate_report).grid(row=2, column=0, columnspan=2, pady=5)
        tk.Button(frame, text="Export CSV", command=self.export_csv).grid(row=3, column=0, columnspan=2, pady=5)

        self.tree = ttk.Treeview(self, columns=("ID", "Date", "Total"), show="headings")
        for col in ("ID", "Date", "Total"):
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True, pady=10)

    def generate_report(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        start_date = self.start_entry.get() or None
        end_date = self.end_entry.get() or None
        sales = self.sale_model.get_sales_report(start_date, end_date)
        for s in sales:
            self.tree.insert("", "end", values=s)

    def export_csv(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".csv")
        if not file_path:
            return
        with open(file_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Date", "Total"])
            for item in self.tree.get_children():
                writer.writerow(self.tree.item(item)['values'])
        messagebox.showinfo("Exported", f"Report saved to {file_path}")
