from flask_restful import Resource
from flask import make_response, jsonify
class PersonResource(Resource):
    def get(self):
        d = {'id' : [1,2,3]}
        return make_response(jsonify(d))
    
    def post(self):
        pass