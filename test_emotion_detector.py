"""
Test suite for emotion_detector module using pytest
"""

import pytest
from emotion_detector import emotion_detector


def test_emotion_detector_happy_text():
    """Test emotion detection with a happy text."""
    text = "I am so happy and excited today!"
    result = emotion_detector(text)
    
    assert isinstance(result, dict)
    assert 'anger' in result
    assert 'disgust' in result
    assert 'fear' in result
    assert 'joy' in result
    assert 'sadness' in result
    assert 'dominant_emotion' in result
    
    assert isinstance(result['anger'], (int, float))
    assert isinstance(result['disgust'], (int, float))
    assert isinstance(result['fear'], (int, float))
    assert isinstance(result['joy'], (int, float))
    assert isinstance(result['sadness'], (int, float))
    assert isinstance(result['dominant_emotion'], str)


def test_emotion_detector_sad_text():
    """Test emotion detection with a sad text."""
    text = "I feel really sad and depressed about this situation."
    result = emotion_detector(text)
    
    assert isinstance(result, dict)
    assert 'dominant_emotion' in result
    assert result['dominant_emotion'] in ['anger', 'disgust', 'fear', 'joy', 'sadness']


def test_emotion_detector_angry_text():
    """Test emotion detection with an angry text."""
    text = "I am furious and angry about this mistake!"
    result = emotion_detector(text)
    
    assert isinstance(result, dict)
    assert all(key in result for key in ['anger', 'disgust', 'fear', 'joy', 'sadness', 'dominant_emotion'])


def test_emotion_detector_fear_text():
    """Test emotion detection with a fearful text."""
    text = "I am afraid and worried about what might happen."
    result = emotion_detector(text)
    
    assert isinstance(result, dict)
    assert result['dominant_emotion'] in ['anger', 'disgust', 'fear', 'joy', 'sadness']


def test_emotion_detector_neutral_text():
    """Test emotion detection with neutral text."""
    text = "The weather is sunny today."
    result = emotion_detector(text)
    
    assert isinstance(result, dict)
    assert all(key in result for key in ['anger', 'disgust', 'fear', 'joy', 'sadness', 'dominant_emotion'])
    # All scores should be between 0 and 1
    assert 0 <= result['anger'] <= 1
    assert 0 <= result['disgust'] <= 1
    assert 0 <= result['fear'] <= 1
    assert 0 <= result['joy'] <= 1
    assert 0 <= result['sadness'] <= 1


def test_emotion_detector_empty_string():
    """Test emotion detection with empty string raises ValueError."""
    with pytest.raises(ValueError, match="Invalid input"):
        emotion_detector("")


def test_emotion_detector_whitespace_only():
    """Test emotion detection with whitespace-only input raises ValueError."""
    with pytest.raises(ValueError, match="Invalid input"):
        emotion_detector("   ")


def test_emotion_detector_response_structure():
    """Test that the response has the correct structure."""
    text = "This is a test sentence."
    result = emotion_detector(text)
    
    # Check all required keys are present
    required_keys = ['anger', 'disgust', 'fear', 'joy', 'sadness', 'dominant_emotion']
    assert all(key in result for key in required_keys)
    
    # Check dominant_emotion is one of the valid emotions
    assert result['dominant_emotion'] in ['anger', 'disgust', 'fear', 'joy', 'sadness']
    
    # Check that all scores are numeric
    assert all(isinstance(result[key], (int, float)) for key in ['anger', 'disgust', 'fear', 'joy', 'sadness'])

