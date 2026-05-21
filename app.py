from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    date = request.form['date']
    time = request.form['time']

    with open('appointments.txt', 'a') as file:
        file.write(f'{name}, {email}, {date}, {time}\n')

    return redirect('/list')

@app.route('/list')  
def list_appointments():
    appointments = []

    try:
        with open('appointments.txt', 'r') as file:
            for line in file:
                data = line.strip().split(',')
                appointments.append(data)
    except FileNotFoundError:
        pass

    return render_template('list.html', appointments=appointments)

if __name__ == '__main__':
    app.run(debug=True, port=8000)