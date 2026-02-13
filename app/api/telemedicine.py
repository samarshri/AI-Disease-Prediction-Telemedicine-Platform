from flask import Blueprint, jsonify, request
from app.models.medical import Appointment, MedicalRecord
from app.models.user import Patient, Doctor
from app.extensions import db
from datetime import datetime

telemedicine_bp = Blueprint('telemedicine', __name__)

@telemedicine_bp.route('/appointments', methods=['POST'])
def create_appointment():
    data = request.get_json()
    # Simple validation: assumes patient_id and doctor_id are passed
    if not data.get('patient_id') or not data.get('doctor_id'):
        return jsonify({'error': 'Missing patient or doctor ID'}), 400
    
    appointment = Appointment(
        patient_id=data['patient_id'],
        doctor_id=data['doctor_id'],
        appointment_time=datetime.strptime(data.get('time'), '%Y-%m-%d %H:%M:%S') if data.get('time') else datetime.utcnow(),
        notes=data.get('notes')
    )
    db.session.add(appointment)
    db.session.commit()
    return jsonify({'message': 'Appointment scheduled', 'id': appointment.id}), 201

@telemedicine_bp.route('/appointments/<int:user_id>', methods=['GET'])
def get_appointments(user_id):
    # Determine if user is patient or doctor (simplified logic)
    # In real app, check auth token
    role = request.args.get('role', 'patient')
    
    if role == 'patient':
        appointments = Appointment.query.filter_by(patient_id=user_id).all()
    else:
        appointments = Appointment.query.filter_by(doctor_id=user_id).all()
        
    return jsonify([{
        'id': a.id,
        'time': a.appointment_time,
        'status': a.status,
        'notes': a.notes
    } for a in appointments])

@telemedicine_bp.route('/records', methods=['POST'])
def add_record():
    data = request.get_json()
    record = MedicalRecord(
        patient_id=data['patient_id'],
        doctor_id=data['doctor_id'],
        diagnosis=data['diagnosis'],
        treatment=data['treatment']
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({'message': 'Medical record added', 'id': record.id}), 201

@telemedicine_bp.route('/records/<int:patient_id>', methods=['GET'])
def get_records(patient_id):
    records = MedicalRecord.query.filter_by(patient_id=patient_id).all()
    return jsonify([{
        'id': r.id,
        'diagnosis': r.diagnosis,
        'treatment': r.treatment,
        'created_at': r.created_at
    } for r in records])
