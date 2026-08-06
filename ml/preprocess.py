import pandas as pd
import re

def clean_text(text):
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

def load_and_preprocess_data(file_path):
    df = pd.read_csv(file_path)
    # Assuming columns are 'situation' and 'risk_level' based on dataset
    df['cleaned_situation'] = df['situation'].apply(clean_text)
    return df