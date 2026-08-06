def analyze_situation_severity(situation):
    text = situation.lower()
    high_risk_keywords = ['attack', 'follow', 'chase', 'knife', 'gun', 'grab', 'trapped', 'dark', 'isolated', 'hurt']
    
    score = sum(1 for word in high_risk_keywords if word in text)
    
    if score >= 2 or len(text) > 50:
        return "High Risk"
    elif score == 1:
        return "Moderate Risk"
    else:
        return "Safe"