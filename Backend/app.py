import os
from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# ---------------- APP SETUP ----------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placetrack.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ---------------- MODELS ----------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))
    role = db.Column(db.String(50))


class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    role = db.Column(db.String(100))
    package = db.Column(db.String(50))
    deadline = db.Column(db.String(50))
    slots = db.Column(db.Integer)


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer)
    company_id = db.Column(db.Integer)
    status = db.Column(db.String(50), default="Applied")


# ---------------- CREATE DB ----------------
with app.app_context():
    db.create_all()

# ---------------- HOME ROUTE ----------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------- REGISTER ----------------
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data or "email" not in data:
        return jsonify({"msg": "Invalid data"}), 400

    # check if user exists
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"msg": "User already exists"})

    user = User(
        name=data.get("name"),
        email=data.get("email"),
        password=data.get("password"),
        role=data.get("role", "student")
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"msg": "Registered successfully"})

# ---------------- LOGIN ----------------
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    user = User.query.filter_by(
        email=data.get("email"),
        password=data.get("password")
    ).first()

    if user:
        return jsonify({
            "msg": "Login successful",
            "userId": user.id,
            "role": user.role
        })

    return jsonify({"msg": "Invalid credentials"})

# ---------------- ADD COMPANY (ADMIN) ----------------
@app.route("/companies", methods=["POST"])
def add_company():
    data = request.get_json()

    company = Company(
        name=data.get("name"),
        role=data.get("role"),
        package=data.get("package"),
        deadline=data.get("deadline"),
        slots=data.get("slots")
    )

    db.session.add(company)
    db.session.commit()

    return jsonify({"msg": "Company added successfully"})

# ---------------- GET COMPANIES ----------------
@app.route("/companies", methods=["GET"])
def get_companies():
    companies = Company.query.all()

    result = []
    for c in companies:
        result.append({
            "id": c.id,
            "name": c.name,
            "role": c.role,
            "package": c.package,
            "deadline": c.deadline,
            "slots": c.slots
        })

    return jsonify(result)

# ---------------- APPLY ----------------
@app.route("/apply", methods=["POST"])
def apply():
    data = request.get_json()

    app_entry = Application(
        student_id=data.get("student_id"),
        company_id=data.get("company_id")
    )

    db.session.add(app_entry)
    db.session.commit()

    return jsonify({"msg": "Applied successfully"})

# ---------------- GET APPLICATIONS ----------------
@app.route("/applications/<int:student_id>", methods=["GET"])
def applications(student_id):
    apps = Application.query.filter_by(student_id=student_id).all()

    result = []
    for a in apps:
        result.append({
            "company_id": a.company_id,
            "status": a.status
        })

    return jsonify(result)

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)