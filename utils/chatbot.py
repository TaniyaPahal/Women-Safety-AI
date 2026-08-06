def get_bot_response(user_message):
    msg = user_message.lower()
    
    if any(word in msg for word in ["help", "emergency", "bachao", "sos", "danger"]):
        return "🚨 Please press the SOS button immediately or call your emergency contacts! How can I assist you right now?"
    elif any(word in msg for word in ["unsafe", "risk", "scared", "fear", "follow"]):
        return "⚠️ If you feel unsafe, please move to a crowded, well-lit public place immediately and use the 'Predict Risk' feature."
    elif any(word in msg for word in ["hello", "hi", "hey", "start"]):
        return "👋 Hello! I am your Women Safety AI Assistant. How can I help you stay safe today?"
    elif any(word in msg for word in ["thank", "thanks", "ok"]):
        return "You're welcome! Stay safe, and remember I'm here if you need anything else."
    else:
        return "I'm here for your safety. Please stay alert, and don't hesitate to use the SOS feature in case of any emergency."