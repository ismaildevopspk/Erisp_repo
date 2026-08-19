from flask import Flask, jsonify
import json

app = Flask(__name__)

with open("employees.json") as f:
    employees = json.load(f)

@app.route("/")
def home():
    return "Employee Directory API"

@app.route("/employees")
def get_employees():
    return jsonify(employees)

@app.route("/employees/<int:id>")
def get_employee(id):
    for emp in employees:
        if emp["id"] == id:
            return jsonify(emp)
    return {"error": "Employee not found"}, 404

app.run(host="0.0.0.0", port=6002)
