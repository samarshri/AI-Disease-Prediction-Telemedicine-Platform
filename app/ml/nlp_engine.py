import re

class NLP_Engine:
    def __init__(self):
        # Basic dictionary mapping for common symptoms to standardized terms
        self.symptom_map = {
            "headache": "headache",
            "pain in head": "headache",
            "fever": "fever",
            "high temp": "fever",
            "cough": "cough",
            "runny nose": "runny_nose",
            "sore throat": "sore_throat",
            "fatigue": "fatigue",
            "tired": "fatigue",
            "chest pain": "chest_pain",
            "breathless": "shortness_of_breath"
        }

    def extract_symptoms(self, text):
        """
        Extracts symptoms from user input text using regex and keyword mapping.
        """
        text = text.lower()
        found_symptoms = set()

        for key, value in self.symptom_map.items():
            if re.search(r'\b' + re.escape(key) + r'\b', text):
                found_symptoms.add(value)
        
        return list(found_symptoms)

    def analyze(self, text):
        """
        Returns structured analysis of the input text.
        """
        symptoms = self.extract_symptoms(text)
        return {
            "symptoms_identified": symptoms,
            "raw_text": text
        }
