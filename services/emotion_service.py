def detect_emotion(text: str):
    text = text.lower()

    if "happy" in text or "good" in text or "great" in text:
        return "happy"

    elif "sad" in text or "bad" in text or "cry" in text:
        return "sad"

    elif "angry" in text or "mad" in text:
        return "angry"

    elif "love" in text:
        return "love"

    else:
        return "neutral"