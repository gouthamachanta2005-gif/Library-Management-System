from flask import Flask, render_template, request, redirect, url_for, flash, Response
import sqlite3
from pathlib import Path
from contextlib import contextmanager
from datetime import date, timedelta
from concepts import run_concept_demos

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "library.db"

app = Flask(__name__)
app.secret_key = "change-this-secret-key"


@contextmanager
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


@app.context_processor
def inject_today():
    return {"today_label": date.today().strftime("%A, %d %B %Y")}


def init_db():
    with get_db() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT NOT NULL,
            isbn TEXT UNIQUE,
            total_copies INTEGER NOT NULL DEFAULT 1 CHECK(total_copies >= 0),
            available_copies INTEGER NOT NULL DEFAULT 1 CHECK(available_copies >= 0)
        );
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT
        );
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            issue_date TEXT NOT NULL,
            due_date TEXT NOT NULL,
            return_date TEXT,
            status TEXT NOT NULL DEFAULT 'Issued',
            FOREIGN KEY(book_id) REFERENCES books(id),
            FOREIGN KEY(member_id) REFERENCES members(id)
        );
        """)
        count = db.execute("SELECT COUNT(*) FROM books").fetchone()[0]
        if count == 0:
            sample_books = [
                ("Python Crash Course", "Eric Matthes", "Programming", "9781593279288", 4, 4),
                ("Clean Code", "Robert C. Martin", "Programming", "9780132350884", 3, 3),
                ("The Alchemist", "Paulo Coelho", "Fiction", "9780062315007", 5, 5),
                ("Wings of Fire", "A. P. J. Abdul Kalam", "Biography", "9788173711466", 2, 2),
                ("Atomic Habits", "James Clear", "Self Help", "9780735211292", 3, 3),
            ]
            db.executemany("""INSERT INTO books
                (title, author, category, isbn, total_copies, available_copies)
                VALUES (?, ?, ?, ?, ?, ?)""", sample_books)


@app.route("/")
def dashboard():
    with get_db() as db:
        stats = {
            "books": db.execute("SELECT COALESCE(SUM(total_copies),0) FROM books").fetchone()[0],
            "available": db.execute("SELECT COALESCE(SUM(available_copies),0) FROM books").fetchone()[0],
            "members": db.execute("SELECT COUNT(*) FROM members").fetchone()[0],
            "issued": db.execute("SELECT COUNT(*) FROM transactions WHERE status='Issued'").fetchone()[0],
            "overdue": db.execute("SELECT COUNT(*) FROM transactions WHERE status='Issued' AND due_date < ?", (date.today().isoformat(),)).fetchone()[0],
        }
        recent = db.execute("""
            SELECT t.id, b.title, m.name, t.issue_date, t.due_date, t.status
            FROM transactions t JOIN books b ON b.id=t.book_id
            JOIN members m ON m.id=t.member_id ORDER BY t.id DESC LIMIT 6
        """).fetchall()
    return render_template("dashboard.html", stats=stats, recent=recent)


@app.route("/books")
def books():
    q = request.args.get("q", "").strip()
    with get_db() as db:
        rows = db.execute("""SELECT * FROM books
            WHERE title LIKE ? OR author LIKE ? OR category LIKE ? OR isbn LIKE ?
            ORDER BY title""", tuple([f"%{q}%"] * 4)).fetchall()
    return render_template("books.html", books=rows, q=q)


@app.route("/books/add", methods=["POST"])
def add_book():
    try:
        title = request.form["title"].strip()
        author = request.form["author"].strip()
        category = request.form["category"].strip()
        isbn = request.form.get("isbn", "").strip() or None
        copies = int(request.form["copies"])
        if not title or not author or not category or copies < 1:
            raise ValueError("Enter valid book details and at least one copy.")
        with get_db() as db:
            db.execute("""INSERT INTO books
                (title, author, category, isbn, total_copies, available_copies)
                VALUES (?, ?, ?, ?, ?, ?)""", (title, author, category, isbn, copies, copies))
        flash("Book added successfully.", "success")
    except (ValueError, sqlite3.IntegrityError) as exc:
        flash(f"Could not add book: {exc}", "error")
    return redirect(url_for("books"))


@app.route("/books/<int:book_id>/delete", methods=["POST"])
def delete_book(book_id):
    try:
        with get_db() as db:
            active = db.execute("SELECT COUNT(*) FROM transactions WHERE book_id=? AND status='Issued'", (book_id,)).fetchone()[0]
            if active:
                raise ValueError("This book has an active issue. Return it before deleting.")
            db.execute("DELETE FROM books WHERE id=?", (book_id,))
        flash("Book deleted.", "success")
    except (ValueError, sqlite3.IntegrityError) as exc:
        flash(str(exc), "error")
    return redirect(url_for("books"))


@app.route("/members")
def members():
    q = request.args.get("q", "").strip()
    with get_db() as db:
        rows = db.execute("""SELECT * FROM members
            WHERE name LIKE ? OR email LIKE ? OR phone LIKE ? ORDER BY name""",
            (f"%{q}%", f"%{q}%", f"%{q}%")).fetchall()
    return render_template("members.html", members=rows, q=q)


@app.route("/members/add", methods=["POST"])
def add_member():
    try:
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form.get("phone", "").strip()
        if not name or "@" not in email:
            raise ValueError("Enter a name and valid email address.")
        with get_db() as db:
            db.execute("INSERT INTO members(name,email,phone) VALUES(?,?,?)", (name,email,phone))
        flash("Member registered successfully.", "success")
    except (ValueError, sqlite3.IntegrityError) as exc:
        flash(f"Could not register member: {exc}", "error")
    return redirect(url_for("members"))


@app.route("/members/<int:member_id>/delete", methods=["POST"])
def delete_member(member_id):
    try:
        with get_db() as db:
            active = db.execute("SELECT COUNT(*) FROM transactions WHERE member_id=? AND status='Issued'", (member_id,)).fetchone()[0]
            if active:
                raise ValueError("Member has an active book issue.")
            db.execute("DELETE FROM members WHERE id=?", (member_id,))
        flash("Member deleted.", "success")
    except (ValueError, sqlite3.IntegrityError) as exc:
        flash(str(exc), "error")
    return redirect(url_for("members"))


@app.route("/issue", methods=["GET", "POST"])
def issue_book():
    if request.method == "POST":
        try:
            book_id = int(request.form["book_id"])
            member_id = int(request.form["member_id"])
            with get_db() as db:
                book = db.execute("SELECT * FROM books WHERE id=?", (book_id,)).fetchone()
                member = db.execute("SELECT * FROM members WHERE id=?", (member_id,)).fetchone()
                if not book or not member:
                    raise ValueError("Select a valid book and member.")
                if book["available_copies"] < 1:
                    raise ValueError("No copies of this book are currently available.")
                today = date.today()
                due = today + timedelta(days=14)
                db.execute("UPDATE books SET available_copies=available_copies-1 WHERE id=?", (book_id,))
                db.execute("""INSERT INTO transactions(book_id,member_id,issue_date,due_date)
                    VALUES(?,?,?,?)""", (book_id,member_id,today.isoformat(),due.isoformat()))
            flash(f"Book issued. Return by {due.isoformat()}.", "success")
        except (ValueError, sqlite3.Error) as exc:
            flash(f"Could not issue book: {exc}", "error")
        return redirect(url_for("transactions"))
    with get_db() as db:
        book_rows = db.execute("SELECT * FROM books WHERE available_copies>0 ORDER BY title").fetchall()
        member_rows = db.execute("SELECT * FROM members ORDER BY name").fetchall()
    return render_template("issue.html", books=book_rows, members=member_rows)


@app.route("/transactions")
def transactions():
    with get_db() as db:
        rows = db.execute("""
            SELECT t.*, b.title, m.name AS member_name,
            CASE WHEN t.status='Issued' AND t.due_date < ? THEN 1 ELSE 0 END AS overdue
            FROM transactions t JOIN books b ON b.id=t.book_id
            JOIN members m ON m.id=t.member_id ORDER BY t.id DESC
        """, (date.today().isoformat(),)).fetchall()
    return render_template("transactions.html", transactions=rows)


@app.route("/return/<int:transaction_id>", methods=["POST"])
def return_book(transaction_id):
    try:
        with get_db() as db:
            tx = db.execute("SELECT * FROM transactions WHERE id=?", (transaction_id,)).fetchone()
            if not tx or tx["status"] != "Issued":
                raise ValueError("This transaction is already returned or does not exist.")
            db.execute("UPDATE transactions SET status='Returned', return_date=? WHERE id=?",
                       (date.today().isoformat(), transaction_id))
            db.execute("UPDATE books SET available_copies=available_copies+1 WHERE id=?", (tx["book_id"],))
        flash("Book returned successfully.", "success")
    except (ValueError, sqlite3.Error) as exc:
        flash(str(exc), "error")
    return redirect(url_for("transactions"))


@app.route("/export")
def export_csv():
    with get_db() as db:
        rows = db.execute("SELECT id,title,author,category,isbn,total_copies,available_copies FROM books ORDER BY id").fetchall()
    lines = ["id,title,author,category,isbn,total_copies,available_copies"]
    import csv, io
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["id","title","author","category","isbn","total_copies","available_copies"])
    for row in rows:
        writer.writerow(list(row))
    return Response(output.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=library_books.csv"})


@app.route("/concepts")
def concepts():
    results = run_concept_demos()
    return render_template("concepts.html", results=results)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
