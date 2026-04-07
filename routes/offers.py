from flask import Blueprint, request, jsonify
from models.offre_emploi import OffreEmploi
from schemas.offre_schema import OffreEmploiSchema
from app import db

offers_bp = Blueprint('offers', __name__)
offre_schema = OffreEmploiSchema()


def parse_competences(competences):
    if isinstance(competences, str):
        # On suppose que les compétences sont séparées par des virgules
        return [c.strip() for c in competences.split(',') if c.strip()]
    elif isinstance(competences, list):
        return competences
    return []


@offers_bp.route('/offers', methods=['POST'])
def create_offer():
    data = request.get_json()
    errors = offre_schema.validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    offre = OffreEmploi(
        titre=data['titre'],
        description=data['description'],
        salaire=data.get('salaire'),
        competences=parse_competences(data.get('competences', []))
    )
    db.session.add(offre)
    db.session.commit()
    return offre_schema.jsonify(offre), 201

@offers_bp.route('/offers/<int:offer_id>/candidates', methods=['GET'])
def get_candidates_for_offer(offer_id):
    offre = OffreEmploi.query.get_or_404(offer_id)
    candidats = [c.candidat for c in offre.candidatures]
    from schemas.candidat_schema import CandidatSchema
    return jsonify(CandidatSchema(many=True).dump(candidats)), 200
