# 📚 LibraSys – Library Management System

**Python Mini Project | Application Programming (APP) Laboratory**

## 1. Project Overview
LibraSys is a Python-based Library Management System developed as a mini project for the Application Programming (APP) laboratory.
The project provides a simple web-based platform to manage library operations such as book inventory, member registration, issuing and returning books, and transaction tracking.
It demonstrates Python programming concepts, Object-Oriented Programming (OOP), database connectivity, data structures and other advanced Python concepts.

## 2. Features

- **Dashboard:** Displays book, member and issue statistics.
- **Book Management:** Add, edit, delete and search books.
- **Member Management:** Register and manage library members.
- **Issue Books:** Issue available books to registered members.
- **Return Books:** Record returned books and update book availability.
- **Availability Tracking:** Automatically tracks available book copies.
- **Due Date Tracking:** Maintains book due dates and identifies overdue books.
- **Transaction History:** Records book issuing and returning activities.
- **Database Management:** Uses SQLite for persistent data storage.
- **APP Concepts:** Includes a dedicated section demonstrating Python laboratory concepts.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML | Webpage structure |
| CSS | Website styling |
| NumPy | Numerical computations and analysis |
| CSV | Data storage and analysis |
| MongoDB / PyMongo | Optional NoSQL database demonstration |
| Git & GitHub | Version control and hosting |
| Visual Studio Code | Development environment |

## 4. Python Concepts Implemented

The project demonstrates the following concepts from the APP laboratory exercises:

### Basic Python Concepts
- Lists, Tuples, Sets and Dictionaries
- Functions
- Exception Handling
- Command Line Arguments using Argparse
- 
### Advanced Python Concepts
- Iterators and Generators
- NumPy operations
- Boolean Indexing
- CSV file handling
- Multithreading
- Concurrency and Producer-Consumer concepts

### Object-Oriented Programming (OOP)
- Classes and Objects
- Constructors
- Inheritance
- Polymorphism
- Abstraction
- Abstract Base Classes

### Database Concepts
- SQLite database connectivity
- CRUD operations (Create, Read, Update and Delete)
- MongoDB demonstration (optional)

## 5. Project Structure
```text
LibraSys/
│
├── app.py
├── concepts.py
├── cli.py
├── mongodb_demo.py
├── requirements.txt
├── requirements-mongodb.txt
├── README.md
├── PROJECT_INFO.txt
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── books.html
│   ├── members.html
│   ├── issue.html
│   ├── transactions.html
│   └── concepts.html
│
└── static/
    └── style.css
```

## 6. Installation Requirements
Before running the project, install:
1. Python 3.10 or newer
2. Visual Studio Code
3. Python Extension for VS Code
4. Git (optional, for cloning the repository)
SQLite is included with Python, so a separate database server is not required.

## 7. Installation and Setup
### Step 1: Clone the Repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```
Alternatively, download the repository as a ZIP file and extract it

### Step 2: Open the Project
Open Visual Studio Code and select:
`File → Open Folder → LibraSys`

### Step 3: Create a Virtual Environment
Open the VS Code terminal and execute:
```bash
py -m venv .venv
```

### Step 4: Activate the Virtual Environment
For Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 8. Running the Application
After installing the dependencies, execute:
```bash
python app.py
```
The Flask development server will start.
Open your web browser and visit:
```text
http://127.0.0.1:5000
```
The LibraSys Library Management System will now be accessible locally.
To stop the application, press:
`CTRL + C` in the terminal.

## 9. Database Information
The project uses SQLite as its primary database.
SQLite provides persistent storage for library information without requiring a separate database server.

The database is used to manage:
- Book records
- Member information
- Book issuing and returning records
- Transaction history

The database is created and managed by the application.

## 10. Optional MongoDB Demonstration
The project also includes `mongodb_demo.py` to demonstrate MongoDB database operations.
This is an optional laboratory demonstration and requires a separately configured MongoDB service.
Additional dependencies can be installed using:
```bash
pip install -r requirements-mongodb.txt
```

## 11. Project Objectives
- To develop a functional Library Management System using Python.
- To apply Object-Oriented Programming concepts in a practical application.
- To understand database connectivity and CRUD operations.
- To implement Python data structures and advanced programming concepts.
- To develop a web-based application using Flask.
- To understand the practical applications of Python programming.

## 12. Conclusion
LibraSys demonstrates how Python programming concepts and Object-Oriented Programming can be applied to develop a practical Library Management System.
The project combines web development, database management, data structures and advanced Python concepts into a single application.
**Developed as part of the Application Programming (APP) Laboratory Mini Project.**
