from marshmallow import Schema, fields, validate, validates, ValidationError

class CandidatSchema(Schema):
    id = fields.Int(dump_only=True)
    nom = fields.Str(required=True, validate=validate.Length(min=2, max=120))
    email = fields.Email(required=True)
    bio = fields.Str(required=True, validate=validate.Length(min=10))
    diplome = fields.Str(required=True, validate=validate.Length(min=2, max=255))
    date_creation = fields.DateTime(dump_only=True)
