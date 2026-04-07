from app import db
from datetime import datetime
from models import db

class Candidature(db.Model):
    """Modèle pour représenter une candidature (relation candidat-offre)."""
    __tablename__ = 'candidatures'
    id = db.Column(db.Integer, primary_key=True)
    candidat_id = db.Column(db.Integer, db.ForeignKey('candidats.id'), nullable=False)
    offre_id = db.Column(db.Integer, db.ForeignKey('offres_emploi.id'), nullable=False)
    date_candidature = db.Column(db.DateTime, default=datetime.utcnow)
    statut = db.Column(db.String(50), default='En attente')
    commentaire = db.Column(db.Text, nullable=True)
    # Relations
    offre = db.relationship('OffreEmploi', backref='candidatures_ref', lazy=True)
    candidat = db.relationship('Candidat', backref='candidatures_ref', lazy=True)
    __table_args__ = (db.UniqueConstraint('candidat_id', 'offre_id', name='uix_candidat_offre'),)
    def __repr__(self):
        return f'<Candidature {self.id} - Candidat {self.candidat_id} - Offre {self.offre_id}>'