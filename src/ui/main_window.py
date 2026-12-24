
import tkinter as tk
from tkinter import ttk


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("ClipManager")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)
        self.root.configure(bg="#111318")

        self.setup_styles()
        self.create_layout()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1B1E26",
            foreground="#E5E7EB",
            fieldbackground="#1B1E26",
            rowheight=38,
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#252A35",
            foreground="#AEB6C5",
            font=("Segoe UI", 10, "bold"),
            padding=10
        )

    def create_layout(self):
        # Sidebar
        sidebar = tk.Frame(
            self.root,
            bg="#181B23",
            width=220
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="CLIPMANAGER",
            bg="#181B23",
            fg="#FFFFFF",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=(30, 40))

        tk.Label(
            sidebar,
            text="  ▣  Clipboard History",
            bg="#252A35",
            fg="#FFFFFF",
            font=("Segoe UI", 11),
            anchor="w",
            padx=15,
            pady=12
        ).pack(fill="x", padx=12)

        tk.Label(
            sidebar,
            text="  ★  Favorites",
            bg="#181B23",
            fg="#9CA3AF",
            font=("Segoe UI", 11),
            anchor="w",
            padx=15,
            pady=12
        ).pack(fill="x", padx=12, pady=5)

        # Main content
        content = tk.Frame(self.root, bg="#111318")
        content.pack(side="left", fill="both", expand=True, padx=30, pady=30)

        tk.Label(
            content,
            text="Clipboard History",
            bg="#111318",
            fg="#FFFFFF",
            font=("Segoe UI", 24, "bold")
        ).pack(anchor="w")

        tk.Label(
            content,
            text="Manage your copied items in one place.",
            bg="#111318",
            fg="#8B93A3",
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=(5, 25))

        # Search bar
        search = tk.Entry(
            content,
            bg="#1B1E26",
            fg="#FFFFFF",
            insertbackground="#FFFFFF",
            relief="flat",
            font=("Segoe UI", 12)
        )
        search.pack(fill="x", ipady=12, pady=(0, 25))

        # Clipboard table
        columns = ("content", "date")
        table = ttk.Treeview(
            content,
            columns=columns,
            show="headings"
        )

        table.heading("content", text="CONTENT")
        table.heading("date", text="DATE")

        table.column("content", width=600)
        table.column("date", width=180)

        table.pack(fill="both", expand=True)

        tk.Label(
            content,
            text="No clipboard items yet",
            bg="#111318",
            fg="#6B7280",
            font=("Segoe UI", 10)
        ).pack(pady=15)
