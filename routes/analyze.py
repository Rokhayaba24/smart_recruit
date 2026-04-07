from flask import Blueprint, request, jsonify
from models.offre_emploi import OffreEmploi
from services.ai_service import analyze_match

analyze_bp = Blueprint('analyze', __name__) # Blueprint pour les routes d'analyse de correspondance entre offres et candidats

@analyze_bp.route('/offers/<int:offer_id>/analyze-match', methods=['POST'])
def analyze_offer_match(offer_id):
    offre = OffreEmploi.query.get_or_404(offer_id)
    data = request.get_json()
    candidate_bio = data.get('bio')
    if not candidate_bio:
        return jsonify({'error': 'Le champ bio du candidat est requis.'}), 400
    result = analyze_match(offre.description, candidate_bio)
    if 'error' in result:
        return jsonify({'error': result['error']}), 500
    return jsonify(result), 200
