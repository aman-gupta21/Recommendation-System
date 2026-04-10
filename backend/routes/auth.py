from flask import Blueprint, request, jsonify
from models.database import db, User, Product, Purchase, Rating, ProductView, Recommendation
from datetime import datetime
import jwt
from functools import wraps
import os

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

SECRET_KEY = os.environ.get('JWT_SECRET', 'dev-secret')

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            if token.startswith('Bearer '):
                token = token[7:]
            data = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            current_user_id = data['user_id']
        except Exception as e:
            return jsonify({'message': 'Token is invalid', 'error': str(e)}), 401
        
        return f(current_user_id, *args, **kwargs)
    
    return decorated

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'message': 'Missing required fields'}), 400
        
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'message': 'Email already exists'}), 400
        
        if User.query.filter_by(username=data.get('username', data['email'])).first():
            return jsonify({'message': 'Username already exists'}), 400
        
        user = User(
            email=data['email'],
            username=data.get('username', data['email']),
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
        )
        
        # In production, use werkzeug.security.generate_password_hash
        user.password_hash = data['password']
        
        db.session.add(user)
        db.session.commit()
        
        token = jwt.encode(
            {'user_id': user.id, 'exp': datetime.utcnow() + __import__('datetime').timedelta(days=30)},
            SECRET_KEY,
            algorithm='HS256'
        )
        
        return jsonify({
            'message': 'User registered successfully',
            'user': user.to_dict(),
            'token': token
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error registering user', 'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'message': 'Missing credentials'}), 400
        
        user = User.query.filter_by(email=data['email']).first()
        
        if not user or user.password_hash != data['password']:  # In production, use check_password_hash
            return jsonify({'message': 'Invalid credentials'}), 401
        
        token = jwt.encode(
            {'user_id': user.id, 'exp': datetime.utcnow() + __import__('datetime').timedelta(days=30)},
            SECRET_KEY,
            algorithm='HS256'
        )
        
        return jsonify({
            'message': 'Login successful',
            'user': user.to_dict(),
            'token': token
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error logging in', 'error': str(e)}), 500

@auth_bp.route('/me', methods=['GET'])
@token_required
def get_current_user(current_user_id):
    """Get current user info"""
    try:
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        return jsonify(user.to_dict()), 200
    
    except Exception as e:
        return jsonify({'message': 'Error fetching user', 'error': str(e)}), 500
