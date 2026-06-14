from flask import Flask, render_template, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///coffee.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Coffee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    votes = db.Column(db.Integer, default=0)

with app.app_context():
    db.create_all()

    if Coffee.query.count() == 0:
        coffees = [
            Coffee(name="☕ Espresso"),
            Coffee(name="🥛 Latte"),
            Coffee(name="🍫 Mocha"),
            Coffee(name="🌿 Cappuccino"),
            Coffee(name="🧊 Cold Brew")
        ]
        db.session.add_all(coffees)
        db.session.commit()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/coffees")
def coffees():
    data = Coffee.query.all()

    return jsonify([
        {
            "id": c.id,
            "name": c.name,
            "votes": c.votes
        }
        for c in data
    ])

@app.route("/vote/<int:id>", methods=["POST"])
def vote(id):
    coffee = Coffee.query.get(id)

    if coffee:
        coffee.votes += 1
        db.session.commit()

    return jsonify({
        "success": True
    })

if __name__ == "__main__":
    app.run(debug=True)