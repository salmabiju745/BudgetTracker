import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import re

class BudgetTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Budget Tracker")
        self.root.geometry("900x600")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize database
        self.init_database()
        
        # Current user
        self.current_user = None
        self.current_currency = "$"
        
        # Show welcome page
        self.show_welcome_page()
        
    def init_database(self):
        """Initialize SQLite database and create tables"""
        self.conn = sqlite3.connect('budget_tracker.db')
        self.cursor = self.conn.cursor()
        
        # Create users table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                name TEXT NOT NULL,
                email_phone TEXT NOT NULL,
                currency TEXT NOT NULL,
                income_source TEXT NOT NULL,
                reason TEXT NOT NULL,
                created_date TEXT NOT NULL
            )
        ''')
        
        # Create transactions table with user_id
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                date TEXT NOT NULL,
                type TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')
        self.conn.commit()
    
    def clear_window(self):
        """Clear all widgets from the window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_welcome_page(self):
        """Show welcome page with start button"""
        self.clear_window()
        
        # Create welcome frame
        welcome_frame = tk.Frame(self.root, bg='#4CAF50')
        welcome_frame.pack(fill=tk.BOTH, expand=True)
        
        # Welcome content
        content_frame = tk.Frame(welcome_frame, bg='#4CAF50')
        content_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # App icon/emoji
        icon_label = tk.Label(content_frame, text="💰", font=("Arial", 80), bg='#4CAF50')
        icon_label.pack(pady=20)
        
        # Welcome title
        title_label = tk.Label(content_frame, text="Welcome to Budget Tracker", 
                              font=("Arial", 28, "bold"), bg='#4CAF50', fg='white')
        title_label.pack(pady=10)
        
        # Welcome message
        message_label = tk.Label(content_frame, 
                                text="Take control of your finances!\nTrack expenses, manage income, and achieve your goals.",
                                font=("Arial", 14), bg='#4CAF50', fg='white', justify='center')
        message_label.pack(pady=20)
        
        # Start button
        start_btn = tk.Button(content_frame, text="Get Started", command=self.show_auth_page,
                             bg='white', fg='#4CAF50', font=("Arial", 16, "bold"),
                             width=20, height=2, cursor='hand2', relief=tk.RAISED, bd=3)
        start_btn.pack(pady=30)
    
    def show_auth_page(self):
        """Show login/create account selection page"""
        self.clear_window()
        
        # Create auth frame
        auth_frame = tk.Frame(self.root, bg='#2196F3')
        auth_frame.pack(fill=tk.BOTH, expand=True)
        
        # Content frame
        content_frame = tk.Frame(auth_frame, bg='#2196F3')
        content_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Title
        title_label = tk.Label(content_frame, text="Budget Tracker", 
                              font=("Arial", 32, "bold"), bg='#2196F3', fg='white')
        title_label.pack(pady=30)
        
        # Subtitle
        subtitle_label = tk.Label(content_frame, text="Please select an option to continue",
                                 font=("Arial", 14), bg='#2196F3', fg='white')
        subtitle_label.pack(pady=10)
        
        # Buttons frame
        button_frame = tk.Frame(content_frame, bg='#2196F3')
        button_frame.pack(pady=40)
        
        # Login button
        login_btn = tk.Button(button_frame, text="🔑 Login", command=self.show_login_page,
                             bg='white', fg='#2196F3', font=("Arial", 16, "bold"),
                             width=20, height=2, cursor='hand2', relief=tk.RAISED, bd=3)
        login_btn.pack(pady=15)
        
        # Create account button
        signup_btn = tk.Button(button_frame, text="✨ Create Account", command=self.show_signup_page,
                              bg='#4CAF50', fg='white', font=("Arial", 16, "bold"),
                              width=20, height=2, cursor='hand2', relief=tk.RAISED, bd=3)
        signup_btn.pack(pady=15)
    
    def show_login_page(self):
        """Show login page"""
        self.clear_window()
        
        # Create login frame
        login_frame = tk.Frame(self.root, bg='#f0f0f0')
        login_frame.pack(fill=tk.BOTH, expand=True)
        
        # Content frame
        content_frame = tk.Frame(login_frame, bg='white', relief=tk.RAISED, bd=3)
        content_frame.place(relx=0.5, rely=0.5, anchor='center', width=450, height=400)
        
        # Title
        title_label = tk.Label(content_frame, text="Login to Your Account", 
                              font=("Arial", 20, "bold"), bg='white', fg='#333')
        title_label.pack(pady=30)
        
        # Username
        username_frame = tk.Frame(content_frame, bg='white')
        username_frame.pack(pady=15, padx=40, fill=tk.X)
        tk.Label(username_frame, text="Username:", font=("Arial", 11), bg='white', width=12, anchor='w').pack()
        self.login_username = tk.Entry(username_frame, font=("Arial", 12), relief=tk.SOLID, bd=1)
        self.login_username.pack(fill=tk.X, ipady=5)
        
        # Password
        password_frame = tk.Frame(content_frame, bg='white')
        password_frame.pack(pady=15, padx=40, fill=tk.X)
        tk.Label(password_frame, text="Password:", font=("Arial", 11), bg='white', width=12, anchor='w').pack()
        self.login_password = tk.Entry(password_frame, font=("Arial", 12), show='*', relief=tk.SOLID, bd=1)
        self.login_password.pack(fill=tk.X, ipady=5)
        
        # Login button
        login_btn = tk.Button(content_frame, text="Login", command=self.login_user,
                             bg='#2196F3', fg='white', font=("Arial", 12, "bold"),
                             width=25, height=2, cursor='hand2')
        login_btn.pack(pady=25)
        
        # Back button
        back_btn = tk.Button(content_frame, text="← Back", command=self.show_auth_page,
                            bg='#999', fg='white', font=("Arial", 10), cursor='hand2', width=10)
        back_btn.pack(pady=5)
    
    def show_signup_page(self):
        """Show create account page"""
        self.clear_window()
        
        # Create signup frame with scrollbar
        signup_frame = tk.Frame(self.root, bg='#f0f0f0')
        signup_frame.pack(fill=tk.BOTH, expand=True)
        
        # Canvas and scrollbar for scrolling
        canvas = tk.Canvas(signup_frame, bg='#f0f0f0', highlightthickness=0)
        scrollbar = ttk.Scrollbar(signup_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#f0f0f0')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((450, 0), window=scrollable_frame, anchor="n")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Content frame
        content_frame = tk.Frame(scrollable_frame, bg='white', relief=tk.RAISED, bd=3)
        content_frame.pack(pady=30, padx=50)
        
        # Title
        title_label = tk.Label(content_frame, text="Create Your Account", 
                              font=("Arial", 20, "bold"), bg='white', fg='#333')
        title_label.pack(pady=20)
        
        # Form fields
        fields_frame = tk.Frame(content_frame, bg='white')
        fields_frame.pack(pady=10, padx=40)
        
        # 1. Name
        tk.Label(fields_frame, text="1) Enter your name:", font=("Arial", 11), bg='white', anchor='w').pack(fill=tk.X, pady=(10,5))
        self.signup_name = tk.Entry(fields_frame, font=("Arial", 11), relief=tk.SOLID, bd=1)
        self.signup_name.pack(fill=tk.X, ipady=5)
        
        # 2. Email/Phone
        tk.Label(fields_frame, text="2) Enter your email or phone number:", font=("Arial", 11), bg='white', anchor='w').pack(fill=tk.X, pady=(15,5))
        self.signup_email = tk.Entry(fields_frame, font=("Arial", 11), relief=tk.SOLID, bd=1)
        self.signup_email.pack(fill=tk.X, ipady=5)
        
        # Username
        tk.Label(fields_frame, text="Username (for login):", font=("Arial", 11), bg='white', anchor='w').pack(fill=tk.X, pady=(15,5))
        self.signup_username = tk.Entry(fields_frame, font=("Arial", 11), relief=tk.SOLID, bd=1)
        self.signup_username.pack(fill=tk.X, ipady=5)
        
        # 3. Password
        tk.Label(fields_frame, text="3) Create a password:", font=("Arial", 11), bg='white', anchor='w').pack(fill=tk.X, pady=(15,5))
        tk.Label(fields_frame, text="(At least 8 characters, must contain letters and numbers)", 
                font=("Arial", 9), bg='white', fg='#666', anchor='w').pack(fill=tk.X)
        self.signup_password = tk.Entry(fields_frame, font=("Arial", 11), show='*', relief=tk.SOLID, bd=1)
        self.signup_password.pack(fill=tk.X, ipady=5)
        
        # 4. Confirm Password
        tk.Label(fields_frame, text="4) Confirm your password:", font=("Arial", 11), bg='white', anchor='w').pack(fill=tk.X, pady=(15,5))
        self.signup_confirm = tk.Entry(fields_frame, font=("Arial", 11), show='*', relief=tk.SOLID, bd=1)
        self.signup_confirm.pack(fill=tk.X, ipady=5)
        
        # 5. Currency
        tk.Label(fields_frame, text="5) Choose currency:", font=("Arial", 11), bg='white', anchor='w').pack(fill=tk.X, pady=(15,5))
        self.signup_currency = ttk.Combobox(fields_frame, font=("Arial", 11), state='readonly',
                                           values=["$ - USD", "€ - EUR", "£ - GBP", "¥ - JPY", "₹ - INR", "৳ - BDT"])
        self.signup_currency.pack(fill=tk.X, ipady=5)
        self.signup_currency.current(0)
        
        # 6. Income Source
        tk.Label(fields_frame, text="6) Income source:", font=("Arial", 11), bg='white', anchor='w').pack(fill=tk.X, pady=(15,5))
        self.signup_income = ttk.Combobox(fields_frame, font=("Arial", 11),
                                         values=["Salary", "Business", "Freelance", "Investment", "Other"])
        self.signup_income.pack(fill=tk.X, ipady=5)
        self.signup_income.current(0)
        
        # 7. Reason
        tk.Label(fields_frame, text="7) Reason for using:", font=("Arial", 11), bg='white', anchor='w').pack(fill=tk.X, pady=(15,5))
        self.signup_reason = ttk.Combobox(fields_frame, font=("Arial", 11),
                                         values=["Personal Finance", "Business Tracking", "Save Money", "Budget Planning", "Expense Analysis"])
        self.signup_reason.pack(fill=tk.X, ipady=5)
        self.signup_reason.current(0)
        
        # Create account button
        create_btn = tk.Button(content_frame, text="Create Account", command=self.create_account,
                              bg='#4CAF50', fg='white', font=("Arial", 12, "bold"),
                              width=25, height=2, cursor='hand2')
        create_btn.pack(pady=25)
        
        # Back button
        back_btn = tk.Button(content_frame, text="← Back", command=self.show_auth_page,
                            bg='#999', fg='white', font=("Arial", 10), cursor='hand2', width=10)
        back_btn.pack(pady=5)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mouse wheel to scroll
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
    
    def create_account(self):
        """Validate and create new account"""
        try:
            name = self.signup_name.get().strip()
            email_phone = self.signup_email.get().strip()
            username = self.signup_username.get().strip()
            password = self.signup_password.get()
            confirm = self.signup_confirm.get()
            currency = self.signup_currency.get().split(' - ')[0]
            income_source = self.signup_income.get()
            reason = self.signup_reason.get()
            
            # Validation
            if not all([name, email_phone, username, password, confirm, currency, income_source, reason]):
                messagebox.showerror("Error", "All fields are required!")
                return
            
            # Check username length
            if len(username) < 3:
                messagebox.showerror("Error", "Username must be at least 3 characters!")
                return
            
            # Check password length
            if len(password) < 8:
                messagebox.showerror("Error", "Password must be at least 8 characters!")
                return
            
            # Check password contains letters and numbers
            if not re.search(r'[A-Za-z]', password) or not re.search(r'[0-9]', password):
                messagebox.showerror("Error", "Password must contain both letters and numbers!")
                return
            
            # Check passwords match
            if password != confirm:
                messagebox.showerror("Error", "Passwords do not match!")
                return
            
            # Check if username already exists
            self.cursor.execute('SELECT id FROM users WHERE username=?', (username,))
            if self.cursor.fetchone():
                messagebox.showerror("Error", "Username already exists! Please choose another.")
                return
            
            # Insert new user
            self.cursor.execute('''
                INSERT INTO users (username, password, name, email_phone, currency, income_source, reason, created_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (username, password, name, email_phone, currency, income_source, reason, 
                  datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            self.conn.commit()
            
            messagebox.showinfo("Success", "Account has been created successfully! 🎉\nPlease login with your credentials.")
            self.show_auth_page()
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def login_user(self):
        """Login user"""
        username = self.login_username.get().strip()
        password = self.login_password.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password!")
            return
        
        # Check credentials
        self.cursor.execute('SELECT id, name, currency FROM users WHERE username=? AND password=?', 
                          (username, password))
        user = self.cursor.fetchone()
        
        if user:
            self.current_user = user[0]
            self.current_currency = user[2]
            messagebox.showinfo("Success", f"Welcome back, {user[1]}! 🎉")
            self.show_main_app()
        else:
            messagebox.showerror("Error", "Invalid username or password!")
    
    def show_main_app(self):
        """Show main budget tracker app"""
        self.clear_window()
        self.root.geometry("1000x650")
        
        # Top bar with logout
        top_bar = tk.Frame(self.root, bg='#2196F3', height=50)
        top_bar.pack(fill=tk.X)
        
        tk.Label(top_bar, text="💰 Budget Tracker", font=("Arial", 16, "bold"), 
                bg='#2196F3', fg='white').pack(side=tk.LEFT, padx=20, pady=10)
        
        logout_btn = tk.Button(top_bar, text="Logout", command=self.logout,
                              bg='white', fg='#2196F3', font=("Arial", 10, "bold"),
                              cursor='hand2', width=10)
        logout_btn.pack(side=tk.RIGHT, padx=20, pady=10)
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left side - Input form
        left_frame = tk.Frame(main_frame, bg='white', relief=tk.RAISED, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Form title
        form_title = tk.Label(left_frame, text="Add Transaction", 
                             font=("Arial", 14, "bold"), bg='white')
        form_title.pack(pady=10)
        
        # Date
        date_frame = tk.Frame(left_frame, bg='white')
        date_frame.pack(pady=5, padx=20, fill=tk.X)
        tk.Label(date_frame, text="Date:", bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.date_entry = tk.Entry(date_frame, width=25)
        self.date_entry.pack(side=tk.LEFT, padx=5)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Type
        type_frame = tk.Frame(left_frame, bg='white')
        type_frame.pack(pady=5, padx=20, fill=tk.X)
        tk.Label(type_frame, text="Type:", bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.type_var = tk.StringVar(value="Expense")
        type_combo = ttk.Combobox(type_frame, textvariable=self.type_var, 
                                 values=["Income", "Expense"], state='readonly', width=23)
        type_combo.pack(side=tk.LEFT, padx=5)
        
        # Category
        category_frame = tk.Frame(left_frame, bg='white')
        category_frame.pack(pady=5, padx=20, fill=tk.X)
        tk.Label(category_frame, text="Category:", bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.category_var = tk.StringVar(value="Food")
        category_combo = ttk.Combobox(category_frame, textvariable=self.category_var,
                                     values=["Food", "Transport", "Shopping", "Bills", 
                                            "Salary", "Entertainment", "Healthcare", "Other"], width=23)
        category_combo.pack(side=tk.LEFT, padx=5)
        
        # Amount
        amount_frame = tk.Frame(left_frame, bg='white')
        amount_frame.pack(pady=5, padx=20, fill=tk.X)
        tk.Label(amount_frame, text="Amount:", bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.amount_entry = tk.Entry(amount_frame, width=25)
        self.amount_entry.pack(side=tk.LEFT, padx=5)
        
        # Description
        desc_frame = tk.Frame(left_frame, bg='white')
        desc_frame.pack(pady=5, padx=20, fill=tk.X)
        tk.Label(desc_frame, text="Description:", bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.desc_entry = tk.Entry(desc_frame, width=25)
        self.desc_entry.pack(side=tk.LEFT, padx=5)
        
        # Buttons
        button_frame = tk.Frame(left_frame, bg='white')
        button_frame.pack(pady=20)
        
        add_btn = tk.Button(button_frame, text="Add Transaction", command=self.add_transaction,
                           bg='#4CAF50', fg='white', font=("Arial", 10, "bold"), 
                           width=15, cursor='hand2')
        add_btn.pack(side=tk.LEFT, padx=5)
        
        delete_btn = tk.Button(button_frame, text="Delete Selected", command=self.delete_transaction,
                              bg='#f44336', fg='white', font=("Arial", 10, "bold"), 
                              width=15, cursor='hand2')
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        # Summary section
        summary_frame = tk.Frame(left_frame, bg='#e3f2fd', relief=tk.RAISED, bd=2)
        summary_frame.pack(pady=10, padx=20, fill=tk.BOTH)
        
        tk.Label(summary_frame, text="Summary", font=("Arial", 12, "bold"), 
                bg='#e3f2fd').pack(pady=5)
        
        self.income_label = tk.Label(summary_frame, text=f"Total Income: {self.current_currency}0.00", 
                                     font=("Arial", 10), bg='#e3f2fd', fg='#2e7d32')
        self.income_label.pack(pady=2)
        
        self.expense_label = tk.Label(summary_frame, text=f"Total Expenses: {self.current_currency}0.00", 
                                      font=("Arial", 10), bg='#e3f2fd', fg='#c62828')
        self.expense_label.pack(pady=2)
        
        self.balance_label = tk.Label(summary_frame, text=f"Balance: {self.current_currency}0.00", 
                                      font=("Arial", 11, "bold"), bg='#e3f2fd', fg='#1565c0')
        self.balance_label.pack(pady=5)
        
        # Right side - Transaction list
        right_frame = tk.Frame(main_frame, bg='white', relief=tk.RAISED, bd=2)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Transaction list title
        list_title = tk.Label(right_frame, text="Transaction History", 
                             font=("Arial", 14, "bold"), bg='white')
        list_title.pack(pady=10)
        
        # Treeview for transactions
        tree_frame = tk.Frame(right_frame, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.tree = ttk.Treeview(tree_frame, columns=("Date", "Type", "Category", "Amount", "Description"),
                                show='headings', yscrollcommand=scrollbar.set, height=15)
        scrollbar.config(command=self.tree.yview)
        
        # Column headings
        self.tree.heading("Date", text="Date")
        self.tree.heading("Type", text="Type")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Amount", text="Amount")
        self.tree.heading("Description", text="Description")
        
        # Column widths
        self.tree.column("Date", width=100)
        self.tree.column("Type", width=80)
        self.tree.column("Category", width=100)
        self.tree.column("Amount", width=80)
        self.tree.column("Description", width=150)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Chart button
        chart_btn = tk.Button(right_frame, text="📊 View Chart", command=self.show_chart,
                             bg='#2196F3', fg='white', font=("Arial", 10, "bold"), 
                             cursor='hand2')
        chart_btn.pack(pady=10)
        
        # Load user's transactions
        self.refresh_transactions()
        self.update_summary()
    
    def add_transaction(self):
        """Add a new transaction to the database"""
        try:
            date = self.date_entry.get()
            trans_type = self.type_var.get()
            category = self.category_var.get()
            amount = float(self.amount_entry.get())
            description = self.desc_entry.get()
            
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than 0")
                return
            
            # Insert into database
            self.cursor.execute('''
                INSERT INTO transactions (user_id, date, type, category, amount, description)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (self.current_user, date, trans_type, category, amount, description))
            self.conn.commit()
            
            # Clear form
            self.amount_entry.delete(0, tk.END)
            self.desc_entry.delete(0, tk.END)
            
            # Refresh display
            self.refresh_transactions()
            self.update_summary()
            
            messagebox.showinfo("Success", "Transaction added successfully!")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def delete_transaction(self):
        """Delete selected transaction"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a transaction to delete")
            return
        
        # Get transaction ID from the selected item
        item = self.tree.item(selected[0])
        values = item['values']
        
        # Find and delete the transaction
        self.cursor.execute('''
            DELETE FROM transactions 
            WHERE user_id=? AND date=? AND type=? AND category=? AND amount=? AND description=?
        ''', (self.current_user, values[0], values[1], values[2], values[3], values[4]))
        self.conn.commit()
        
        # Refresh display
        self.refresh_transactions()
        self.update_summary()
        
        messagebox.showinfo("Success", "Transaction deleted successfully!")
    
    def refresh_transactions(self):
        """Refresh the transaction list"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Fetch all transactions for current user
        self.cursor.execute('''
            SELECT date, type, category, amount, description 
            FROM transactions 
            WHERE user_id=?
            ORDER BY date DESC
        ''', (self.current_user,))
        transactions = self.cursor.fetchall()
        
        # Insert into treeview
        for trans in transactions:
            self.tree.insert('', tk.END, values=trans)
    
    def update_summary(self):
        """Update the summary section"""
        # Calculate total income
        self.cursor.execute('SELECT SUM(amount) FROM transactions WHERE user_id=? AND type="Income"', 
                          (self.current_user,))
        income = self.cursor.fetchone()[0] or 0
        
        # Calculate total expenses
        self.cursor.execute('SELECT SUM(amount) FROM transactions WHERE user_id=? AND type="Expense"', 
                          (self.current_user,))
        expenses = self.cursor.fetchone()[0] or 0
        
        # Calculate balance
        balance = income - expenses
        
        # Update labels
        self.income_label.config(text=f"Total Income: {self.current_currency}{income:.2f}")
        self.expense_label.config(text=f"Total Expenses: {self.current_currency}{expenses:.2f}")
        self.balance_label.config(text=f"Balance: {self.current_currency}{balance:.2f}")
    
    def show_chart(self):
        """Show expense chart by category"""
        # Fetch expense data by category for current user
        self.cursor.execute('''
            SELECT category, SUM(amount) 
            FROM transactions 
            WHERE user_id=? AND type="Expense" 
            GROUP BY category
        ''', (self.current_user,))
        data = self.cursor.fetchall()
        
        if not data:
            messagebox.showinfo("Info", "No expense data to display")
            return
        
        categories = [row[0] for row in data]
        amounts = [row[1] for row in data]
        
        # Create chart window
        chart_window = tk.Toplevel(self.root)
        chart_window.title("Expense Chart")
        chart_window.geometry("600x500")
        
        # Create pie chart
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=90)
        ax.set_title("Expenses by Category", fontsize=14, fontweight='bold')
        
        # Embed chart in tkinter window
        canvas = FigureCanvasTkAgg(fig, chart_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def logout(self):
        """Logout current user"""
        self.current_user = None
        self.current_currency = "$"
        messagebox.showinfo("Logout", "You have been logged out successfully!")
        self.show_auth_page()
    
    def __del__(self):
        """Close database connection"""
        if hasattr(self, 'conn'):
            self.conn.close()

# Main execution
if __name__ == "__main__":
    root = tk.Tk()
    app = BudgetTrackerApp(root)
    root.mainloop()