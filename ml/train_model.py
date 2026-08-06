import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import joblib

# Dataset ka sahi naam aur path dein
df = pd.read_csv('../dataset/women_safety_dataset_advanced.csv')
print("Dataset loaded successfully! Shape:", df.shape)

# Dataset ke columns 'Message' aur 'Label' hain, unhe yahan use karein
X = df['Message']
y = df['Label']

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

model = RandomForestClassifier()
model.fit(X_vec, y)

# Sahi models folder mein save karein
joblib.dump(model, '../models/model.pkl')
joblib.dump(vectorizer, '../models/vectorizer.pkl')
print("Model saved successfully!")