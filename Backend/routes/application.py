from flask import Blueprint, request, jsonify
from models import db, Application

application_bp = Blueprint('application', __name__)

# APPLY
@application_bp.route('/', methods=['POST'])
def apply():
    data = request.json

    app = Application(
        student_id=data['student_id'],
        company_id=data['company_id']
    )

    db.session.add(app)
    db.session.commit()

    return jsonify({"msg": "Applied successfully"})


# GET STUDENT APPLICATIONS
@application_bp.route('/<int:student_id>', methods=['GET'])
def get_apps(student_id):
    apps = Application.query.filter_by(student_id=student_id).all()

    result = []
    for a in apps:
        result.append({
            "company_id": a.company_id,
            "status": a.status
        })

    return jsonify(result)