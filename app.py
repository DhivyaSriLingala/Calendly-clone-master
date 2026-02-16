from flask import Flask, render_template, request,redirect,url_for,jsonify
import mysql.connector

db={
    'host': 'localhost',
    'user': 'root',
    'password': 'Srisudha@7224',
    'database': 'calendly',
}
app=Flask(__name__)

@app.route('/')
def me():
    return render_template("index.html")

if __name__=="__main__":
    app.run(debug=True)
