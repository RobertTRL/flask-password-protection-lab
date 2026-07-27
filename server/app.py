#!/usr/bin/env python3

from flask import request, session
from flask_restful import Resource

from config import app, db, api
from models import User, UserSchema

class ClearSession(Resource):

    def delete(self):
    
        session['page_views'] = None
        session['user_id'] = None

        return {}, 204

class Signup(Resource):
    def post(self):
        pass

class CheckSession(Resource):
    def get(self):
        user_id = session.get('user_id', None)
        
        if user_id is None:
            return {}, 204
        
        user = User.query.get(user_id)
        
        return UserSchema().dump(user), 200

class Login(Resource):
    def post(self):
        pass

class Logout(Resource):
    def delete(self):
        pass

api.add_resource(ClearSession, '/clear', endpoint='clear')
api.add_resource(Signup, '/signup', endpoint='signup')
api.add_resource(CheckSession, '/check_session', endpoint='check_session')
api.add_resource(Login, '/login', endpoint='login')
api.add_resource(Logout, '/logout', endpoint='logout')

if __name__ == '__main__':
    app.run(port=5555, debug=True)
