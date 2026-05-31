from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Initialize the database
def init_db():
    conn = sqlite3.connect('appointments.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS appointments
                 (name TEXT, email TEXT, date TEXT, time TEXT, speciality TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Routes
# Home page with the appointment form
@app.route('/')
def home():
    return render_template('form.html')

# Handle form submission
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    date = request.form['date']
    time = request.form['time']
    speciality = request.form['speciality']
    # Save to the database
    conn = sqlite3.connect('appointments.db')
    c = conn.cursor()
    c.execute("INSERT INTO appointments (name, email, date, time, speciality) VALUES (?, ?, ?, ?, ?)",
              (name, email, date, time, speciality))
    conn.commit()
    conn.close()

    return redirect('/list')

# List all appointments
@app.route('/list')  
def list_appointments():
    appointments = []
    conn = sqlite3.connect('appointments.db')
    c = conn.cursor()
    c.execute("SELECT * FROM appointments")
    appointments = c.fetchall()
    conn.close()

    # Sort the appointments by date and time
    appointments.sort(key=lambda x: (x[2], x[3]))

    return render_template('list.html', appointments=appointments)

if __name__ == '__main__':
    app.run(debug=True, port=8000)