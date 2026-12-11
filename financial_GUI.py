# ============================================================
# Week 5 Task: GUI-Based Financial Management System
# Version 2.0 — Upgraded UI
# Features: Modern Dark Theme, Rounded Colorful Buttons,
#            Search/Filter Bar, Hover Effects, Stats Cards
# Library: Tkinter (built-in, no install needed)
# File: gui_app.py
# ============================================================

# --- IMPORTS ---
import tkinter as tk                         # Main GUI library
from tkinter import messagebox               # Popup alert boxes
from tkinter import ttk                      # Advanced widgets (Treeview table)
import json                                  # Save/load data as JSON file
import os                                    # Check if file exists
from datetime import date                    # Get today's date


# ============================================================
# SECTION 1: COLORS & STYLE CONSTANTS
# All colors defined in one place — easy to change later!
# ============================================================

# --- Dark Theme Palette ---
BG_MAIN      = "#0f1923"    # Very dark navy — main window background
BG_CARD      = "#1a2535"    # Slightly lighter — card/panel background
BG_INPUT     = "#243447"    # Input field background
ACCENT_TEAL  = "#00d4aa"    # Bright teal — primary accent color
ACCENT_BLUE  = "#3b9eff"    # Blue — secondary accent
TEXT_WHITE   = "#f0f4f8"    # Main text color
TEXT_MUTED   = "#8899aa"    # Muted/secondary text
BORDER_COLOR = "#2a3f55"    # Subtle borders

# --- Button Colors (each button has its own color) ---
BTN_ADD    = "#00c98d"      # Green  — Add
BTN_VIEW   = "#3b9eff"      # Blue   — View
BTN_UPDATE = "#f59e0b"      # Amber  — Update
BTN_DELETE = "#ef4444"      # Red    — Delete
BTN_CLEAR  = "#6366f1"      # Purple — Clear
BTN_SEARCH = "#00d4aa"      # Teal   — Search

# --- Font Definitions ---
FONT_TITLE  = ("Segoe UI", 18, "bold")
FONT_HEADER = ("Segoe UI", 11, "bold")
FONT_BODY   = ("Segoe UI", 10)
FONT_SMALL  = ("Segoe UI", 9)
FONT_STAT   = ("Segoe UI", 20, "bold")


# ============================================================
# SECTION 2: FILE HANDLING (Backend — Persistence)
# Save and load transaction data from a JSON file.
# ============================================================

DATA_FILE = "transactions.json"


def load_transactions():
    """Load saved transactions from file. Returns empty list if no file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_transactions(transactions):
    """Write all transactions to the JSON file (overwrites each time)."""
    with open(DATA_FILE, "w") as f:
        json.dump(transactions, f, indent=4)


# ============================================================
# SECTION 3: BACKEND LOGIC
# Pure functions — no GUI code here. Clean separation!
# ============================================================

def add_transaction(transactions, txn_id, txn_date, amount, description):
    """Validate and add a new transaction. Returns (success, message)."""
    if not txn_id or not txn_date or not amount or not description:
        return False, "All fields are required. Please fill every box."
    try:
        amount = float(amount)
    except ValueError:
        return False, "Amount must be a valid number (e.g. 500 or 99.99)."
    if amount <= 0:
        return False, "Amount must be greater than zero."
    for t in transactions:
        if t["id"] == txn_id:
            return False, f"ID '{txn_id}' already exists. Use a unique Transaction ID."
    transactions.append({"id": txn_id, "date": txn_date,
                          "amount": amount, "description": description})
    return True, "Transaction added successfully!"


def delete_transaction(transactions, txn_id):
    """Remove transaction by ID. Returns (success, message)."""
    for i, t in enumerate(transactions):
        if t["id"] == txn_id:
            transactions.pop(i)
            return True, f"Transaction '{txn_id}' deleted."
    return False, f"No transaction found with ID '{txn_id}'."


def update_transaction(transactions, txn_id, new_date, new_amount, new_description):
    """Update fields of an existing transaction. Returns (success, message)."""
    for t in transactions:
        if t["id"] == txn_id:
            if new_amount:
                try:
                    new_amount = float(new_amount)
                except ValueError:
                    return False, "Amount must be a valid number."
                if new_amount <= 0:
                    return False, "Amount must be greater than zero."
                t["amount"] = new_amount
            if new_date:        t["date"]        = new_date
            if new_description: t["description"] = new_description
            return True, f"Transaction '{txn_id}' updated!"
    return False, f"Transaction ID '{txn_id}' not found."


def get_total(transactions):
    """Sum all transaction amounts."""
    return sum(t["amount"] for t in transactions)


def search_transactions(transactions, keyword):
    """
    Filter transactions by keyword.
    Searches across ID, Date, Amount, and Description fields.
    Returns a list of matching transactions.
    """
    keyword = keyword.lower().strip()
    if not keyword:
        return transactions                  # Empty search → return all
    return [
        t for t in transactions
        if keyword in t["id"].lower()
        or keyword in t["date"].lower()
        or keyword in t["description"].lower()
        or keyword in str(t["amount"])
    ]


# ============================================================
# SECTION 4: CUSTOM ROUNDED BUTTON WIDGET
# Tkinter doesn't support rounded buttons natively.
# We draw them on a Canvas to get that modern rounded look.
# ============================================================

class RoundedButton(tk.Canvas):
    """
    A custom button drawn on a Canvas with rounded corners.
    Supports hover color change and click action.
    """

    def __init__(self, parent, text, color, command,
                 width=160, height=38, radius=18, **kwargs):
        super().__init__(parent, width=width, height=height,
                         bg=BG_CARD, highlightthickness=0, **kwargs)

        self.command  = command              # Function to call on click
        self.color    = color                # Normal button color
        self.hover_c  = self._darken(color)  # Slightly darker on hover
        self.width    = width
        self.height   = height
        self.radius   = radius
        self.text     = text

        self._draw(self.color)               # Draw the button initially

        # Bind mouse events
        self.bind("<Enter>",    self._on_enter)   # Mouse moves over
        self.bind("<Leave>",    self._on_leave)   # Mouse moves away
        self.bind("<Button-1>", self._on_click)   # Mouse click

    def _darken(self, hex_color):
        """Make a color slightly darker for the hover effect."""
        hex_color = hex_color.lstrip("#")
        r, g, b = (int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        # Reduce each channel by 25 (clamp to 0)
        r, g, b = max(0, r-25), max(0, g-25), max(0, b-25)
        return f"#{r:02x}{g:02x}{b:02x}"

    def _draw(self, color):
        """Draw rounded rectangle + centered text on the canvas."""
        self.delete("all")                   # Clear previous drawing
        w, h, r = self.width, self.height, self.radius

        # Draw rounded rectangle using arcs + lines
        self.create_arc(0,   0,   r*2, r*2, start=90,  extent=90,  fill=color, outline=color)
        self.create_arc(w-r*2, 0,   w,   r*2, start=0,   extent=90,  fill=color, outline=color)
        self.create_arc(0,   h-r*2, r*2, h,   start=180, extent=90,  fill=color, outline=color)
        self.create_arc(w-r*2, h-r*2, w, h,   start=270, extent=90,  fill=color, outline=color)
        self.create_rectangle(r, 0, w-r, h, fill=color, outline=color)
        self.create_rectangle(0, r, w, h-r, fill=color, outline=color)

        # Draw the button label text
        self.create_text(w//2, h//2, text=self.text,
                         fill="white", font=("Segoe UI", 10, "bold"))

    def _on_enter(self, e):
        """Hover: redraw with darker color."""
        self._draw(self.hover_c)
        self.config(cursor="hand2")          # Hand cursor

    def _on_leave(self, e):
        """Un-hover: restore original color."""
        self._draw(self.color)

    def _on_click(self, e):
        """Click: call the assigned command function."""
        self.command()

# ============================================================
# SECTION 5: MAIN APPLICATION CLASS (GUI)
# Builds and manages the entire visual interface.
# ============================================================

class FinancialApp:

    def __init__(self, root):
        self.root = root
        self.root.title("💰 Financial Management System v2.0")
        self.root.geometry("1000x680")
        self.root.resizable(True, True)
        self.root.configure(bg=BG_MAIN)

        # Load existing data from file
        self.transactions = load_transactions()

        # Build all visual sections top-to-bottom
        self._build_header()         # Title banner
        self._build_stats_cards()    # Summary stat cards
        self._build_input_section()  # Input fields
        self._build_search_bar()     # Search/filter bar ← NEW
        self._build_table()          # Transactions table
        self._build_footer()         # Bottom total bar

        self.refresh_table()         # Show data on startup

    # ----------------------------------------------------------
    # HEADER — Top title banner
    # ----------------------------------------------------------
    def _build_header(self):
        frame = tk.Frame(self.root, bg=BG_CARD, pady=14)
        frame.pack(fill="x")

        # Teal left accent stripe
        accent = tk.Frame(frame, bg=ACCENT_TEAL, width=5)
        accent.pack(side="left", fill="y", padx=(0, 16))

        # Title text
        tk.Label(frame, text="💰  Financial Management System",
                 font=FONT_TITLE, bg=BG_CARD, fg=TEXT_WHITE).pack(side="left")

    # ----------------------------------------------------------
    # STATS CARDS — 3 summary boxes at the top
    # ----------------------------------------------------------
    def _build_stats_cards(self):
        """Create 3 summary cards: Total, Count, Highest."""
        self.stats_frame = tk.Frame(self.root, bg=BG_MAIN)
        self.stats_frame.pack(fill="x", padx=12, pady=8)

        # We store label references so we can update them later
        self.lbl_total   = self._make_stat_card("Total Amount",      "PKR 0",  ACCENT_TEAL, 0)
        self.lbl_count   = self._make_stat_card("Transactions",       "0",     ACCENT_BLUE, 1)
        self.lbl_highest = self._make_stat_card("Highest Transaction","PKR 0",  BTN_UPDATE,  2)

    def _make_stat_card(self, title, value, accent_color, col):
        """Build one stat card and return the value Label for later updates."""
        card = tk.Frame(self.stats_frame, bg=BG_CARD, padx=18, pady=12,
                        highlightbackground=accent_color, highlightthickness=2)
        card.grid(row=0, column=col, sticky="ew", padx=6)
        self.stats_frame.grid_columnconfigure(col, weight=1)

        # Colored top bar
        tk.Frame(card, bg=accent_color, height=3).pack(fill="x")

        tk.Label(card, text=title, font=FONT_SMALL,
                 bg=BG_CARD, fg=TEXT_MUTED).pack(anchor="w", pady=(6, 0))

        lbl = tk.Label(card, text=value, font=FONT_STAT,
                       bg=BG_CARD, fg=TEXT_WHITE)
        lbl.pack(anchor="w")

        return lbl                           # Return so we can update the value later

    def _update_stats(self):
        """Recalculate and refresh all 3 stat cards."""
        total   = get_total(self.transactions)
        count   = len(self.transactions)
        highest = max((t["amount"] for t in self.transactions), default=0)

        self.lbl_total.config(text=f"PKR {total:,.0f}")
        self.lbl_count.config(text=str(count))
        self.lbl_highest.config(text=f"PKR {highest:,.0f}")

    # ----------------------------------------------------------
    # INPUT FIELDS — Where user types transaction data
    # ----------------------------------------------------------
    def _build_input_section(self):
        form = tk.Frame(self.root, bg=BG_CARD, padx=18, pady=14)
        form.pack(fill="x", padx=12, pady=(0, 6))

        tk.Label(form, text="Transaction Details", font=FONT_HEADER,
                 bg=BG_CARD, fg=ACCENT_TEAL).grid(
                 row=0, column=0, columnspan=8, sticky="w", pady=(0, 10))

        def make_field(label, row, col):
            """Helper: creates label + styled entry, returns the Entry widget."""
            tk.Label(form, text=label, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_MUTED).grid(
                     row=row, column=col, sticky="w", padx=(0, 4), pady=3)

            e = tk.Entry(form, width=20, font=FONT_BODY,
                         bg=BG_INPUT, fg=TEXT_WHITE,
                         insertbackground=ACCENT_TEAL,   # Cursor color
                         relief="flat", bd=6)
            e.grid(row=row, column=col+1, padx=(0, 18), pady=3, ipady=4)
            return e

        # Row 1: ID and Date
        self.entry_id   = make_field("Transaction ID:", 1, 0)
        self.entry_date = make_field("Date (YYYY-MM-DD):", 1, 2)
        self.entry_date.insert(0, str(date.today()))   # Pre-fill today's date

        # Row 2: Amount and Description
        self.entry_amount = make_field("Amount (PKR):", 2, 0)
        self.entry_desc   = make_field("Description:", 2, 2)

        # --- BUTTONS ROW (using our custom RoundedButton) ---
        btn_row = tk.Frame(form, bg=BG_CARD)
        btn_row.grid(row=3, column=0, columnspan=8, pady=(12, 2))

        # Each button: (label, color, command)
        buttons = [
            ("➕  Add",     BTN_ADD,    self.handle_add),
            ("🔍  View All", BTN_VIEW,   self.refresh_table),
            ("✏️  Update",  BTN_UPDATE, self.handle_update),
            ("🗑️  Delete",  BTN_DELETE, self.handle_delete),
            ("🧹  Clear",   BTN_CLEAR,  self.clear_fields),
        ]

        for i, (text, color, cmd) in enumerate(buttons):
            RoundedButton(btn_row, text=text, color=color,
                          command=cmd, width=150, height=38).grid(
                          row=0, column=i, padx=7)

    # ----------------------------------------------------------
    # SEARCH BAR ← NEW FEATURE
    # ----------------------------------------------------------
    def _build_search_bar(self):
        """Search bar that filters the table in real-time as user types."""
        bar = tk.Frame(self.root, bg=BG_MAIN, padx=12)
        bar.pack(fill="x", pady=(2, 4))

        tk.Label(bar, text="🔎  Search:", font=FONT_BODY,
                 bg=BG_MAIN, fg=TEXT_MUTED).pack(side="left", padx=(0, 8))

        # StringVar lets us detect every keystroke
        self.search_var = tk.StringVar()
        self.search_var.trace("w", self._on_search_change)   # Fires on every key press

        search_entry = tk.Entry(bar, textvariable=self.search_var,
                                font=FONT_BODY, width=35,
                                bg=BG_INPUT, fg=TEXT_WHITE,
                                insertbackground=ACCENT_TEAL,
                                relief="flat", bd=6)
        search_entry.pack(side="left", ipady=5)

        # Clear search button
        RoundedButton(bar, text="✕ Clear Search", color=BTN_CLEAR,
                      command=self._clear_search,
                      width=130, height=32).pack(side="left", padx=10)

        # Result count label
        self.search_result_lbl = tk.Label(bar, text="", font=FONT_SMALL,
                                           bg=BG_MAIN, fg=TEXT_MUTED)
        self.search_result_lbl.pack(side="left", padx=8)

    def _on_search_change(self, *args):
        """Called automatically every time user types in search box."""
        keyword = self.search_var.get()
        results = search_transactions(self.transactions, keyword)
        self._populate_table(results)        # Show only matching rows

        # Update result count label
        if keyword.strip():
            self.search_result_lbl.config(
                text=f"{len(results)} result(s) found for '{keyword}'")
        else:
            self.search_result_lbl.config(text="")

    def _clear_search(self):
        """Clear the search box and show all transactions."""
        self.search_var.set("")              # Clears the entry
        self.search_result_lbl.config(text="")

    # ----------------------------------------------------------
    # TABLE — Displays transactions in a styled grid
    # ----------------------------------------------------------
    def _build_table(self):
        tk.Label(self.root, text="Transaction Records",
                 font=FONT_HEADER, bg=BG_MAIN, fg=TEXT_WHITE).pack(
                 anchor="w", padx=14, pady=(4, 2))

        frame = tk.Frame(self.root, bg=BG_MAIN)
        frame.pack(fill="both", expand=True, padx=12, pady=(0, 4))

        # Style the Treeview widget
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview",
                         background=BG_CARD,
                         foreground=TEXT_WHITE,
                         rowheight=28,
                         fieldbackground=BG_CARD,
                         font=FONT_BODY,
                         borderwidth=0)
        style.configure("Treeview.Heading",
                         background="#0f1923",
                         foreground=ACCENT_TEAL,
                         font=FONT_HEADER,
                         relief="flat")
        style.map("Treeview",
                  background=[("selected", "#1f4e6e")],
                  foreground=[("selected", TEXT_WHITE)])

        # Define columns
        cols = ("ID", "Date", "Amount (PKR)", "Description")
        self.table = ttk.Treeview(frame, columns=cols, show="headings", height=13)

        widths = {"ID": 120, "Date": 120, "Amount (PKR)": 140, "Description": 420}
        for col in cols:
            self.table.heading(col, text=col)
            self.table.column(col, width=widths[col], anchor="center")

        # Alternating row colors for readability
        self.table.tag_configure("odd",  background="#1a2535")  # Slightly lighter row
        self.table.tag_configure("even", background="#151f2e")  # Darker row

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Click a row to auto-fill the input fields
        self.table.bind("<<TreeviewSelect>>", self.on_row_click)

    def _populate_table(self, data):
        """Fill the table with a given list of transactions (used by search too)."""
        for row in self.table.get_children():
            self.table.delete(row)

        for i, txn in enumerate(data):
            tag = "odd" if i % 2 == 0 else "even"   # Alternating row colors
            self.table.insert("", "end", tags=(tag,), values=(
                txn["id"],
                txn["date"],
                f"{txn['amount']:,.2f}",
                txn["description"]
            ))

    # ----------------------------------------------------------
    # FOOTER — Bottom status bar
    # ----------------------------------------------------------
    def _build_footer(self):
        self.footer_var = tk.StringVar()
        footer = tk.Frame(self.root, bg=BG_CARD, pady=7)
        footer.pack(fill="x", side="bottom")

        # Left accent stripe
        tk.Frame(footer, bg=ACCENT_TEAL, width=5).pack(side="left", fill="y")

        tk.Label(footer, textvariable=self.footer_var,
                 font=FONT_BODY, bg=BG_CARD, fg=TEXT_MUTED).pack(side="left", padx=12)

        # Right side: "Powered by Tkinter" label
        tk.Label(footer, text="Python Tkinter  ·  Week 5 Assignment",
                 font=FONT_SMALL, bg=BG_CARD, fg=BORDER_COLOR).pack(side="right", padx=12)

        self._update_footer()

    def _update_footer(self):
        total = get_total(self.transactions)
        count = len(self.transactions)
        self.footer_var.set(
            f"  {count} transaction(s)   |   Total: PKR {total:,.2f}")

    # ----------------------------------------------------------
    # TABLE REFRESH — Reload all rows
    # ----------------------------------------------------------
    def refresh_table(self):
        """Show all transactions (clears any active search)."""
        self.search_var.set("")              # Clear search box
        self._populate_table(self.transactions)
        self._update_stats()
        self._update_footer()

    # ----------------------------------------------------------
    # ROW CLICK → Auto-fill input fields
    # ----------------------------------------------------------
    def on_row_click(self, event):
        selected = self.table.selection()
        if not selected:
            return
        values = self.table.item(selected[0])["values"]
        self.clear_fields()
        self.entry_id.insert(0, values[0])
        self.entry_date.insert(0, values[1])
        self.entry_amount.insert(0, str(values[2]).replace(",", ""))
        self.entry_desc.insert(0, values[3])

    # ----------------------------------------------------------
    # CLEAR all input fields
    # ----------------------------------------------------------
    def clear_fields(self):
        for entry in [self.entry_id, self.entry_date,
                      self.entry_amount, self.entry_desc]:
            entry.delete(0, tk.END)
        self.entry_date.insert(0, str(date.today()))  # Reset to today

    # ----------------------------------------------------------
    # EVENT HANDLERS — Button click actions
    # ----------------------------------------------------------
    def handle_add(self):
        """➕ Add button clicked."""
        success, msg = add_transaction(
            self.transactions,
            self.entry_id.get().strip(),
            self.entry_date.get().strip(),
            self.entry_amount.get().strip(),
            self.entry_desc.get().strip()
        )
        if success:
            save_transactions(self.transactions)
            self.refresh_table()
            self.clear_fields()
            messagebox.showinfo("Added ✅", msg)
        else:
            messagebox.showerror("Error ❌", msg)

    def handle_delete(self):
        """🗑️ Delete button clicked."""
        txn_id = self.entry_id.get().strip()
        if not txn_id:
            messagebox.showwarning("Warning", "Enter or click a Transaction ID first.")
            return
        if not messagebox.askyesno("Confirm", f"Delete transaction '{txn_id}'?"):
            return
        success, msg = delete_transaction(self.transactions, txn_id)
        if success:
            save_transactions(self.transactions)
            self.refresh_table()
            self.clear_fields()
            messagebox.showinfo("Deleted ✅", msg)
        else:
            messagebox.showerror("Error ❌", msg)

    def handle_update(self):
        """✏️ Update button clicked."""
        txn_id = self.entry_id.get().strip()
        if not txn_id:
            messagebox.showwarning("Warning", "Enter or click a Transaction ID first.")
            return
        success, msg = update_transaction(
            self.transactions, txn_id,
            self.entry_date.get().strip(),
            self.entry_amount.get().strip(),
            self.entry_desc.get().strip()
        )
        if success:
            save_transactions(self.transactions)
            self.refresh_table()
            self.clear_fields()
            messagebox.showinfo("Updated ✅", msg)
        else:
            messagebox.showerror("Error ❌", msg)


# ============================================================
# SECTION 6: RUN THE APP
# Python starts executing from here (if run directly).
# ============================================================

if __name__ == "__main__":
    root = tk.Tk()              # Create the main window
    app  = FinancialApp(root)   # Build the entire GUI
    root.mainloop()             # Start listening for user actions