from flask import Flask, jsonify, render_template
import requests
import pytest

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.get("/catfact")
def catfact():
    data = requests.get("https://catfact.ninja/fact").json()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
