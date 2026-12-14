from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import date

app = Flask(__name__)
app.secret_key = "change-this-before-deployment"
DB_PATH = Path(__file__).resolve().parent / "lost_found.db"

def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def initialize_database():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL, description TEXT NOT NULL,
            category TEXT NOT NULL, status TEXT NOT NULL,
            location TEXT NOT NULL, report_date TEXT NOT NULL,
            contact TEXT NOT NULL)""")

@app.route("/")
def home():
    initialize_database()
    search = request.args.get("search", "").strip()
    status = request.args.get("status", "").strip()
    sql = "SELECT * FROM items WHERE 1=1"
    params = []
    if search:
        sql += " AND (item_name LIKE ? OR description LIKE ? OR location LIKE ?)"
        term = f"%{search}%"
        params += [term, term, term]
    if status in ("Lost", "Found"):
        sql += " AND status=?"
        params.append(status)
    sql += " ORDER BY report_date DESC, id DESC"
    with db() as con:
        items = con.execute(sql, params).fetchall()
        total = con.execute("SELECT COUNT(*) FROM items").fetchone()[0]
        lost = con.execute("SELECT COUNT(*) FROM items WHERE status='Lost'").fetchone()[0]
        found = con.execute("SELECT COUNT(*) FROM items WHERE status='Found'").fetchone()[0]
    return render_template("index.html", items=items, search=search, status=status,
                           total=total, lost=lost, found=found, today=date.today().isoformat())

@app.route("/report", methods=["POST"])
def report():
    fields = ["item_name", "description", "category", "status", "location", "report_date", "contact"]
    values = [request.form.get(k, "").strip() for k in fields]
    if not all(values) or values[3] not in ("Lost", "Found"):
        flash("Please complete all fields and choose Lost or Found.", "error")
        return redirect(url_for("home"))
    with db() as con:
        con.execute("""INSERT INTO items
            (item_name, description, category, status, location, report_date, contact)
            VALUES (?, ?, ?, ?, ?, ?, ?)""", values)
    flash("Item report added successfully.", "success")
    return redirect(url_for("home"))

@app.route("/delete/<int:item_id>", methods=["POST"])
def delete(item_id):
    with db() as con:
        con.execute("DELETE FROM items WHERE id=?", (item_id,))
    flash("Report deleted.", "success")
    return redirect(url_for("home"))

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
