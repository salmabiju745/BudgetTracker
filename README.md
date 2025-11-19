# Budget Tracker App

A Python desktop application for tracking personal finances with user authentication.

## Features
- User registration and login system
- Add/view/delete transactions
- Income and expense tracking
- Visual charts and reports
- SQLite database
- Multi-user support

## Requirements
- Python 3.8+
- tkinter (included with Python)
- matplotlib
- sqlite3 (included with Python)

## Installation

1. Clone this repository
2. Install required packages:
```bash
pip install matplotlib
```

3. Run the app:
```bash
python budget_tracker.py
```

## Usage
1. Create an account with username and password
2. Login with your credentials
3. Start tracking your income and expenses!

## Database
The app uses SQLite database (`budget_tracker.db`) to store:
- User accounts
- Transactions (income/expenses)

## Screenshots
[Add screenshots here]

## Author
[Your Name]

## License
MIT License
```

**2. Create `.gitignore` file:**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Database (optional - remove this line if you want to include sample data)
budget_tracker.db

# Virtual Environment
venv/
env/
ENV/

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db
```

**3. Create `requirements.txt` file:**
```
matplotlib==3.8.0