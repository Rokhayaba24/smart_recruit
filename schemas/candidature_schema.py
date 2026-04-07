from marshmallow import Schema, fields

class CandidatureSchema(Schema):
    id = fields.Int(dump_only=True)
    candidat_id = fields.Int(required=True)
    offre_id = fields.Int(required=True)
    date_candidature = fields.DateTime(dump_only=True)
    statut = fields.Str(dump_only=True)
    commentaire = fields.Str(allow_none=True)
