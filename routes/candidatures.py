from flask import Blueprint, request, jsonify
from models.candidature import Candidature
from schemas.candidature_schema import CandidatureSchema
from app import db

candidatures_bp = Blueprint('candidatures', __name__)
candidature_schema = CandidatureSchema()

@candidatures_bp.route('/candidatures', methods=['GET'])
def get_all_candidatures():
    candidatures = Candidature.query.all()
    return jsonify(candidature_schema.dump(candidatures, many=True)), 200

@candidatures_bp.route('/candidatures/<int:id>', methods=['GET'])
def get_candidature(id):
    candidature = Candidature.query.get_or_404(id)
    return candidature_schema.jsonify(candidature), 200

@candidatures_bp.route('/candidatures/<int:id>', methods=['PUT'])
def update_candidature(id):
    candidature = Candidature.query.get_or_404(id)
    data = request.get_json()
    errors = candidature_schema.validate(data, partial=True)
    if errors:
        return jsonify({'errors': errors}), 400
    # Mise à jour des champs autorisés
    for field in ['statut', 'commentaire']:
        if field in data:
            setattr(candidature, field, data[field])
    db.session.commit()
    return candidature_schema.jsonify(candidature), 200

@candidatures_bp.route('/candidatures/<int:id>', methods=['DELETE'])
def delete_candidature(id):
    candidature = Candidature.query.get_or_404(id)
    db.session.delete(candidature)
    db.session.commit()
    return jsonify({'message': 'Candidature supprimée.'}), 200
