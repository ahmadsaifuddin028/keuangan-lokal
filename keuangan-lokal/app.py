from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)

# --- Filter untuk Format Rupiah di Jinja2 ---
@app.template_filter('rupiah')
def format_rupiah(value):
    return f"Rp {value:,.0f}".replace(',', '.')

# Fungsi untuk koneksi database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Inisialisasi tabel jika belum ada
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            amount INTEGER NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = get_db_connection()
    transactions = conn.execute('SELECT * FROM transactions ORDER BY date DESC, id DESC').fetchall()
    
    # Kalkulasi Ringkasan
    total_income = sum(t['amount'] for t in transactions if t['type'] == 'pemasukan')
    total_expense = sum(t['amount'] for t in transactions if t['type'] == 'pengeluaran')
    balance = total_income - total_expense
    
    conn.close()
    return render_template('index.html', transactions=transactions, income=total_income, expense=total_expense, balance=balance)

@app.route('/add', methods=('POST',))
def add():
    type = request.form['type']
    amount = request.form['amount']
    category = request.form['category']
    description = request.form['description']
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if type and amount and category:
        conn = get_db_connection()
        conn.execute('INSERT INTO transactions (type, amount, category, description, date) VALUES (?, ?, ?, ?, ?)',
                     (type, int(amount), category, description, date))
        conn.commit()
        conn.close()
        
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM transactions WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5006)