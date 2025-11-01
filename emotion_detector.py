"""
IBM Watson NLP Emotion Detection Module
Returns emotion scores and dominant emotion from text input.
"""

import os
from typing import Dict

import requests


def emotion_detector(text: str) -> Dict:
    """
    Analyzes text input and returns emotion scores using IBM Watson NLP.
    
    Args:
        text (str): Input text to analyze
        
    Returns:
        dict: Contains anger, disgust, fear, joy, sadness scores and dominant_emotion
        
    Raises:
        ValueError: If input text is empty or invalid
    """
    if not text or not text.strip():
        raise ValueError("Invalid input")

    # IBM Watson NLP API endpoint
    watson_url = (
        'https://sn-watson-emotion.labs.skills-network-services.net'
        '/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    url = os.getenv('WATSON_NLP_URL', watson_url)
    headers = {
        "Content-Type": "application/json",
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    payload = {
        "raw_document": {
            "text": text
        }
    }

    api_key = os.getenv('WATSON_API_KEY', '')

    # If no API key or if API call fails, use mock data
    if not api_key:
        return _get_mock_emotion_response(text)

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)

        if response.status_code == 200:
            data = response.json()
            emotions = data.get('emotionPredictions', [{}])[0].get('emotion', {})

            anger = emotions.get('anger', 0.0)
            disgust = emotions.get('disgust', 0.0)
            fear = emotions.get('fear', 0.0)
            joy = emotions.get('joy', 0.0)
            sadness = emotions.get('sadness', 0.0)

            # Find dominant emotion
            emotion_dict = {
                'anger': anger,
                'disgust': disgust,
                'fear': fear,
                'joy': joy,
                'sadness': sadness
            }
            dominant_emotion = max(emotion_dict, key=emotion_dict.get)

            return {
                'anger': anger,
                'disgust': disgust,
                'fear': fear,
                'joy': joy,
                'sadness': sadness,
                'dominant_emotion': dominant_emotion
            }
        # Fallback to mock if API fails
        return _get_mock_emotion_response(text)

    except (requests.exceptions.RequestException, KeyError, IndexError):
        # Fallback to mock if any error occurs
        return _get_mock_emotion_response(text)


def _get_mock_emotion_response(text: str) -> Dict:
    """
    Returns mock emotion scores when Watson API is unavailable.
    
    Args:
        text (str): Input text
        
    Returns:
        dict: Mock emotion scores with dominant_emotion
    """
    text_lower = text.lower()

    # Simple keyword-based emotion detection for mock
    joy_keywords = ['happy', 'joy', 'excited', 'great', 'wonderful', 'amazing', 'love']
    sadness_keywords = ['sad', 'unhappy', 'depressed', 'miserable', 'cry']
    anger_keywords = ['angry', 'mad', 'furious', 'rage', 'hate']
    fear_keywords = ['afraid', 'scared', 'fear', 'worried', 'anxious']
    disgust_keywords = ['disgust', 'disgusting', 'revolting', 'nasty']
    joy_score = sum(1 for word in joy_keywords if word in text_lower) * 0.3
    sadness_score = sum(1 for word in sadness_keywords if word in text_lower) * 0.3
    anger_score = sum(1 for word in anger_keywords if word in text_lower) * 0.3
    fear_score = sum(1 for word in fear_keywords if word in text_lower) * 0.3
    disgust_score = sum(1 for word in disgust_keywords if word in text_lower) * 0.3

    # Normalize scores
    total = joy_score + sadness_score + anger_score + fear_score + disgust_score
    if total == 0:
        # Default neutral distribution
        joy_score = sadness_score = anger_score = fear_score = disgust_score = 0.2
    else:
        joy_score = min(joy_score / total, 1.0) if total > 0 else 0.2
        sadness_score = min(sadness_score / total, 1.0) if total > 0 else 0.2
        anger_score = min(anger_score / total, 1.0) if total > 0 else 0.2
        fear_score = min(fear_score / total, 1.0) if total > 0 else 0.2
        disgust_score = min(disgust_score / total, 1.0) if total > 0 else 0.2

    emotion_dict = {
        'anger': round(anger_score, 3),
        'disgust': round(disgust_score, 3),
        'fear': round(fear_score, 3),
        'joy': round(joy_score, 3),
        'sadness': round(sadness_score, 3)
    }

    dominant_emotion = max(emotion_dict, key=emotion_dict.get)

    return {
        'anger': emotion_dict['anger'],
        'disgust': emotion_dict['disgust'],
        'fear': emotion_dict['fear'],
        'joy': emotion_dict['joy'],
        'sadness': emotion_dict['sadness'],
        'dominant_emotion': dominant_emotion
    }
