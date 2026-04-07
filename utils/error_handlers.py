from flask import jsonify
import requests

def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Ressource non trouvée'}), 404

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Erreur interne du serveur'}), 500

    import requests

    @app.errorhandler(requests.Timeout)
    def handle_timeout(error):
        return jsonify({'error': 'Le service IA a mis trop de temps à répondre (timeout Gemini)'}), 503

