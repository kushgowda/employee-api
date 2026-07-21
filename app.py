from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Employee API Running"
    })

@app.route("/age/<int:birth_year>")
def calculate_age(birth_year):
    age = 2026 - birth_year

    return jsonify({
        "birth_year": birth_year,
        "age": age
    })

if __name__ == "__main__":
    app.run(debug=True)