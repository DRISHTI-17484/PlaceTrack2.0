from flask import Blueprint, request, jsonify
from models import db, Company

company_bp = Blueprint('company', __name__)

# ADD COMPANY
@company_bp.route('/', methods=['POST'])
def add_company():
    data = request.json

    company = Company(
        name=data['name'],
        role=data['role'],
        package=data['package'],
        deadline=data['deadline'],
        slots=data['slots']
    )

    db.session.add(company)
    db.session.commit()

    return jsonify({"msg": "Company added"})


# GET ALL COMPANIES
@company_bp.route('/', methods=['GET'])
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