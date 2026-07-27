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
        data = request.get_json()
        username = data.get('username', None)
        password = data.get('password', None)

        if username is None:
            return {"error": "You must enter a username"}, 404

        if password is None:
            return {"error": "You must enter a password"}, 404

        new_user = User(username=username)
        new_user.password_hash = password

        db.session.add(new_user)
        db.session.commit()

        session['user_id'] = new_user.id

        return UserSchema().dump(new_user), 200

class CheckSession(Resource):
    def get(self):
        user_id = session.get('user_id', None)
        
        if user_id is None:
            return {}, 204
        
        user = User.query.get(user_id)
        
        return UserSchema().dump(user), 200

class Login(Resource):
    def post(self):
        data = request.get_json()
        username = data.get('username', None)
        password = data.get('password', None)
        
        if username is None:
            return {"error": "You must enter a username"}, 404
        
        if password is None:
            return {"error": "You must enter a password"}, 404

        user = User.query.filter(User.username == username).first()

        if not user:
            return {"error": "No such user found in the database"}, 401

        if not user.authenticate(password):
            return {"error": "Incorrect password"}, 401
        
        session['user_id'] = user.id

        return UserSchema().dump(user), 200 
        

class Logout(Resource):
    def delete(self):
        if session.get('user_id', None):
            session['user_id'] = None
            return {}, 204

        return {}, 404
    
api.add_resource(ClearSession, '/clear', endpoint='clear')
api.add_resource(Signup, '/signup', endpoint='signup')
api.add_resource(CheckSession, '/check_session', endpoint='check_session')
api.add_resource(Login, '/login', endpoint='login')
api.add_resource(Logout, '/logout', endpoint='logout')

if __name__ == '__main__':
    app.run(port=5555, debug=True)
