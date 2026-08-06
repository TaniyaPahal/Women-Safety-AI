import joblib
import os

MODEL_PATH = 'ml/model.pkl'
VECTORIZER_PATH = 'ml/vectorizer.pkl'

def predict_risk(situation):
    if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
        # Fallback agar .pkl files na milein
        return "High Risk" if len(situation) > 15 else "Safe"
        
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
    
    try:
        X_vec = vectorizer.transform([situation])
        prediction = model.predict(X_vec)
        return str(prediction[0])
    except Exception as e:
        print("Prediction utility error:", e)
        return "Moderate Risk"