def get_suggestion(emotion: str):

    suggestions = {
        "happy": "Keep up the positive energy and celebrate your progress.",
        "sad": "Take a short walk, listen to music, or talk to someone you trust.",
        "angry": "Try deep breathing exercises and take a short break.",
        "love": "Spend quality time with the people you care about.",
        "neutral": "Reflect on your day and write down your thoughts."
    }

    return suggestions.get(
        emotion,
        "Stay mindful and take care of yourself."
    )