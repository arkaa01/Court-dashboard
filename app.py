from flask import Flask, render_template, request
from scraper import fetch_case_details
import sqlite3
import datetime

app = Flask(__name__)

# Init DB
def init_db():
    conn = sqlite3.connect('court.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_type TEXT,
            case_number TEXT,
            filing_year TEXT,
            query_time TIMESTAMP,
            raw_response TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    case_type = request.form['case_type']
    case_number = request.form['case_number']
    filing_year = request.form['filing_year']

    try:
        data, raw = fetch_case_details(case_type, case_number, filing_year)

        # Log query
        conn = sqlite3.connect('court.db')
        c = conn.cursor()
        c.execute("INSERT INTO queries (case_type, case_number, filing_year, query_time, raw_response) VALUES (?, ?, ?, ?, ?)",
                  (case_type, case_number, filing_year, datetime.datetime.now(), raw))
        conn.commit()
        conn.close()

        return render_template('result.html', data=data)
    except Exception as e:
        return f"<h3>Error: {str(e)}</h3>"

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
