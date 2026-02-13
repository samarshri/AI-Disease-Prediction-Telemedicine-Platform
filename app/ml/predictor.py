import random
from app.ml.nlp_engine import NLP_Engine

class DiseasePredictor:
    def __init__(self):
        self.nlp = NLP_Engine()
        # Mock database of disease-symptom probabilities
        self.disease_knowledge_base = {
            "Common Cold": ["cough", "runny_nose", "sore_throat", "fever"],
            "Flu": ["fever", "headache", "fatigue", "body_ache"],
            "Migraine": ["headache", "nausea", "sensitivity_to_light"],
            "COVID-19": ["fever", "cough", "shortness_of_breath", "loss_of_taste"]
        }

    def predict(self, user_input):
        # 1. Extract symptoms
        symptoms = self.nlp.extract_symptoms(user_input)
        
        if not symptoms:
            return {"disease": "Unknown", "confidence": 0.0, "message": "No symptoms detected. Please describe your condition in more detail."}

        # 2. Match against knowledge base (Simple overlap scoring)
        scores = {}
        for disease, criteria in self.disease_knowledge_base.items():
            match_count = sum(1 for s in symptoms if s in criteria)
            if match_count > 0:
                scores[disease] = match_count / len(criteria)

        # 3. Find best match
        if not scores:
            return {"disease": "Unknown", "confidence": 0.0, "message": "Symptoms detected but no specific disease matched."}

        best_disease = max(scores, key=scores.get)
        confidence = scores[best_disease]

        return {
            "disease": best_disease, 
            "confidence": round(confidence, 2), 
            "symptoms_used": symptoms,
            "messsage": f"Based on your symptoms: {', '.join(symptoms)}"
        }
