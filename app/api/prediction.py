from flask import Blueprint, jsonify, request
from app.ml.predictor import DiseasePredictor

prediction_bp = Blueprint('prediction', __name__)
predictor = DiseasePredictor()

@prediction_bp.route('/', methods=['POST'])
def predict():
    data = request.get_json()
    text = data.get('description', '')
    
    if not text:
        return jsonify({'error': 'No description provided'}), 400

    result = predictor.predict(text)
    return jsonify(result)
