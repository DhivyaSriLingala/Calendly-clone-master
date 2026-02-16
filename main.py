from flask import Flask, request, render_template, redirect, url_for, session
import mysql.connector
from flask_mysqldb import MySQL
import os
app = Flask(__name__)

app.secret_key=os.urandom(24)
# MySQL configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Srisudha@7224'
app.config['MYSQL_DB'] = 'calendly'

mysql = MySQL(app)

@app.route('/')
def index():
    return render_template('index.html')

# Define route for register page
@app.route('/register', methods=['POST'])
def register():
    if request.method == 'POST':
        # Retrieve data from the registration form (register.html)
        name = request.form.get('Name')
        email = request.form.get('Email')

        # Retrieve data from the hidden fields (index.html)
        date = request.form.get('Date')
        time = request.form.get('Time')

        # Insert data into MySQL database
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO registrations (date, time, name, email) VALUES (%s, %s, %s, %s)",
                    (date, time, name, email))
        mysql.connection.commit()
        cur.close()
        print(f"date:{date},Time:{time}")
        # Redirect to a confirmation page or another page as needed
        return redirect(url_for('success'))

    return render_template('register.html')

@app.route('/success')
def success():
    print("Reached the success route")
    return render_template('confirm.html')



@app.route('/register.html')
def register_html():
    return render_template('register.html')

@app.route('/confirm.html')
def confirm_html():
    return render_template('confirm.html')

if __name__ == '__main__':
    app.run(debug=True)
