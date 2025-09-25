# ORM CREATION
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Person(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String, nullable = False)
    numbers = db.relationship('phone', backref='person', lazy=True)

class Phone(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    no = db.Column(db.String, nullable = False)
    person_id = db.Column(db.Integer, db.ForeignKey('person.id'), nullable = False)