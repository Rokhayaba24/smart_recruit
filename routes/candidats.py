from flask import Blueprint, request, jsonify
from models.candidat import Candidat
from schemas.candidat_schema import CandidatSchema
from app import db

candidats_bp = Blueprint('candidats', __name__)
candidat_schema = CandidatSchema()

# Route GET pour lister tous les candidats
@candidats_bp.route('/candidats', methods=['GET'])
def get_candidats():
    candidats = Candidat.query.all()
    return jsonify(CandidatSchema(many=True).dump(candidats)), 200

# Route POST pour enregistrer un candidat
@candidats_bp.route('/candidates', methods=['POST'])
def register_candidat():
    data = request.get_json()
    errors = candidat_schema.validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    # Vérifier unicité email
    if Candidat.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Cet email existe déjà.'}), 409
    candidat = Candidat(
        nom=data['nom'],
        email=data['email'],
        bio=data['bio'],
        diplome=data['diplome']
    )
    db.session.add(candidat)
    db.session.commit()
    return candidat_schema.jsonify(candidat), 201
