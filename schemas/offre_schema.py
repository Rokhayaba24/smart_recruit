from marshmallow import Schema, fields, validate

class OffreEmploiSchema(Schema):
    id = fields.Int(dump_only=True)
    titre = fields.Str(required=True, validate=validate.Length(min=2, max=150))
    description = fields.Str(required=True, validate=validate.Length(min=10))
    date_publication = fields.DateTime(dump_only=True)
    salaire = fields.Float(required=False, allow_none=True)
    competences_requises = fields.Str(required=False, allow_none=True)
