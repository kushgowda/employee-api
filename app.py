from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Employee API Running"
    })

@app.route("/age/<int:birth_year>")
def calculate_age(birth_year):

    if birth_year > 2026:
        return jsonify({
            "error": "Invalid birth year"
        }), 400

    age = 2026 - birth_year

    return jsonify({
        "birth_year": birth_year,
        "age": age
    })