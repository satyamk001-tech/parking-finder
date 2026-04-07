from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/data")
def data():
    with open("data/parking.json") as f:
        parking_data = json.load(f)
    return jsonify(parking_data)

if __name__ == "__main__":
    app.run(debug=True)
