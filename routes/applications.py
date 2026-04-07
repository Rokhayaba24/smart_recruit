from flask import Blueprint, request, jsonify
from models.candidature import Candidature
from models.candidat import Candidat
from models.offre_emploi import OffreEmploi
from schemas.candidature_schema import CandidatureSchema
from app import db

applications_bp = Blueprint('applications', __name__)
candidature_schema = CandidatureSchema()

@applications_bp.route('/apply', methods=['POST'])
def apply():
    data = request.get_json()
    errors = candidature_schema.validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    # Vérifier existence candidat et offre
    candidat = Candidat.query.get(data['candidat_id'])# Vérifier que le candidat existe
    offre = OffreEmploi.query.get(data['offre_id']) # Vérifier que l'offre d'emploi existe
    if not candidat or not offre:
        return jsonify({'error': "Candidat ou offre introuvable."}), 404
    # Vérifier unicité candidature
    if Candidature.query.filter_by(candidat_id=data['candidat_id'], offre_id=data['offre_id']).first():# Vérifier que le candidat n'a pas déjà postulé à cette offre
        return jsonify({'error': "Ce candidat a déjà postulé à cette offre."}), 409
    candidature = Candidature(
        candidat_id=data['candidat_id'],
        offre_id=data['offre_id']
    )
    db.session.add(candidature)
    db.session.commit()
    return candidature_schema.jsonify(candidature), 201
