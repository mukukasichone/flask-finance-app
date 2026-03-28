from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
import csv
import os

app = Flask(__name__)

client = MongoClient(
    "mongodb+srv://mukukasichone_db_user:RO6LwWxk3oSntyQz@cluster0.iadaqmt.mongodb.net/",
    tls=True,
    tlsAllowInvalidCertificates=True
)

db = client["finance_db"]
collection = db["users"]

if not os.path.exists("user_data.csv"):
    with open("user_data.csv", mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Age", "Gender", "Income",
                         "Utilities", "Entertainment",
                         "School Fees", "Shopping", "Healthcare"])
        
class User:
    def __init__(self, age, gender, income, expenses):
        self.age = age
        self.gender = gender
        self.income = income
        self.expenses = expenses

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    age = request.form['age']
    gender = request.form['gender']
    income = request.form['income']

    expenses = {
        "utilities": request.form.get('utilities', 0),
        "entertainment": request.form.get('entertainment', 0),
        "school_fees": request.form.get('school_fees', 0),
        "shopping": request.form.get('shopping', 0),
        "healthcare": request.form.get('healthcare', 0)
    }

    user = User(age, gender, income, expenses)

    # Save to MongoDB
    collection.insert_one({
        "age": age,
        "gender": gender,
        "income": income,
        "expenses": expenses
    })

    # Save to CSV
    with open("user_data.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            age, gender, income,
            expenses["utilities"],
            expenses["entertainment"],
            expenses["school_fees"],
            expenses["shopping"],
            expenses["healthcare"]
        ])

    return redirect('/')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=False)