from flask import Blueprint, jsonify, request
from app.models.user import User, Patient, Doctor
from app.extensions import db
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'error': 'Missing credentials'}), 400
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 400

    user = User(
        username=data['username'],
        email=data.get('email'),
        password_hash=generate_password_hash(data['password']),
        role=data.get('role', 'patient')
    )
    db.session.add(user)
    db.session.commit()

    # Create role-specific profile
    if user.role == 'patient':
        patient = Patient(user_id=user.id)
        db.session.add(patient)
    elif user.role == 'doctor':
        doctor = Doctor(user_id=user.id, specialization=data.get('specialization', 'General'))
        db.session.add(doctor)
    
    db.session.commit()

    return jsonify({'message': 'User registered successfully', 'user_id': user.id}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data.get('username')).first()

    if user and check_password_hash(user.password_hash, data.get('password')):
        return jsonify({'message': 'Login successful', 'user_id': user.id, 'role': user.role})
    
    return jsonify({'error': 'Invalid credentials'}), 401
