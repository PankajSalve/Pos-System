import tkinter as tk
from tkinter import ttk
from ui.product_ui import ProductUI
from ui.billing_ui import BillingUI
from ui.report_ui import ReportUI

def launch_main_app(username, role):
    root = tk.Tk()
    root.title(f"POS System - Logged in as {username} ({role})")
    root.geometry("1200x700")  # Full-size window

    # Notebook for tabs
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True)

    # Dashboard Tab
    dashboard_frame = tk.Frame(notebook)
    tk.Label(dashboard_frame, text=f"Welcome {username}", font=("Arial", 24)).pack(pady=20)
    notebook.add(dashboard_frame, text="Dashboard")

    # Billing Tab
    billing_tab = BillingUI(notebook)
    notebook.add(billing_tab, text="Billing")

    # Products Tab
    product_tab = ProductUI(notebook)
    notebook.add(product_tab, text="Products")

    # Reports Tab
    report_tab = ReportUI(notebook)
    notebook.add(report_tab, text="Reports")

    root.mainloop()
