from flask import Flask, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from config import DevConfig
from models import db, Person, Phone

def createApp():
    app = Flask(__name__)
    #DB CONFIG LOCATION 
    app.config.from_object(DevConfig)

    # ORM AND DATABASE CONNECTION
    db.init_app(app)
    app.app_context().push()
    db.create_all()
    return app

app = createApp()

# <-------Api-------->
from flask_restful import Api
api = Api(app)
from apitest import PersonResource
api.add_resource(PersonResource, '/person/<int:id>')






@app.route('/')
def home():
    return render_template('home.html', persons = Person.query.all())


# <form action="/addNewEntry" method = "post">
@app.route('/addNewEntry', methods = ['POST'])
def addNewEntry():
    name  = request.form.get('name')
    number = request.form.get('number')

    if name and number:
        p = Person(name = name)
        db.session.add(p)
        db.session.commit()

        ph = Phone(no = number , person_id = p.id)
        db.session.add(ph)
        db.session.commit()
    return redirect(url_for('home'))


# <a href="/deletePhone/{{phone.id}}">
@app.route('/deletePhone/<int:id>')
def deletephone(id):
    ph = Phone.query.filter_by(id = id).first()
    if ph:
        db.session.delete(ph)
        db.session.commit()
    return redirect(url_for('home'))


# <a href="/deleteperson/{{person.id}}">
@app.route('/deleteperson/<int:id>')
def deleteperson(id):
    p = Person.query.filter_by(id = id).first()
    if p:
        for ph in p.numbers:
            db.session.delete(ph)
            db.session.commit()
        db.session.delete(p)
        db.session.commit()
    return redirect(url_for('home'))


# <form action="/addPhone/{{person.id}}" method = "post">
@app.route('/addPhone/<int:id>', methods = ['POST'])
def addPhone(id):
    number = request.form.get('number')
    if number:
        ph = Phone(no = number , person_id = id)
        db.session.add(ph)
        db.session.commit()
    return redirect(url_for('home'))



if __name__ == '__main__':
    app.run()








