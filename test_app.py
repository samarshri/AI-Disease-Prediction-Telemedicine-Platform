import requests
import json

def test_prediction():
    url = "http://127.0.0.1:5000/api/predict/"
    payload = {
        "description": "I have a high fever, cough, and loss of taste."
    }
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_prediction()
