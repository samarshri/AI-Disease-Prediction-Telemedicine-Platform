import os
from app import create_app, db
from app.models.user import User, Patient, Doctor
from app.models.medical import Appointment, MedicalRecord

app = create_app(os.getenv('FLASK_CONFIG') or 'default')

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db, 
        'User': User, 
        'Patient': Patient, 
        'Doctor': Doctor,
        'Appointment': Appointment,
        'MedicalRecord': MedicalRecord
    }

if __name__ == '__main__':
    app.run()
