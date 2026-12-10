# LibraSys – Library Management System

A Python Flask mini project demonstrating OOP, data structures, NumPy, CSV, iterators, generators, threading, concurrency, SQLite CRUD, argparse and optional MongoDB CRUD.

## Requirements
- Python 3.10 or newer
- VS Code
- VS Code Python extension

## Run on Windows
Open this folder in VS Code, then open Terminal > New Terminal:

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

If `py` is not recognized, use `python` instead.

## Run on macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

## Features
- Dashboard, book CRUD, member registration, issue/return workflow
- Due dates (14 days) and overdue status
- CSV export
- Lab concepts demonstration page
- SQLite database is created automatically as `library.db`

## Optional lab exercises
Command-line arguments:
```bash
python cli.py --student-id 101 --name "Asha Rao" --marks 87
```

Optional MongoDB CRUD:
1. Install and run MongoDB Community Server, or obtain a MongoDB connection URI.
2. Set the URI in PowerShell: `$env:MONGODB_URI="mongodb://localhost:27017/"`
3. Run: `python mongodb_demo.py`

Install the optional MongoDB driver only if you want to run this extra exercise: `pip install -r requirements-mongodb.txt`. MongoDB is not needed for the web application.

## GitHub
Create a new empty GitHub repository, then run:
```bash
git init
git add .
git commit -m "Initial LibraSys library management system"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

On another laptop, install Python and Git, clone the repository, then follow the Run on Windows steps above.

## Important
- Do not upload `.venv/` or `library.db` to GitHub.
- The database file is generated automatically when the app starts.
- For a classroom demonstration, run the app on the teacher's laptop and open the local URL in a browser.
