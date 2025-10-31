import pytest

from app import create_app
from app.config import TestingConfig
from app.nlp_client import WatsonNLPClient
from app.services.emotion_service import EmotionService


@pytest.fixture
def app():
    """Create and configure a test Flask application."""
    app = create_app(TestingConfig)

    with app.app_context():
        yield app


@pytest.fixture
def client(app):
    """Create a test client for the Flask application."""
    return app.test_client()


@pytest.fixture
def mock_nlp_client():
    """Create a mock NLP client for testing."""
    return WatsonNLPClient(url=None, api_key=None)


@pytest.fixture
def emotion_service(mock_nlp_client):
    """Create an emotion service with mock NLP client."""
    return EmotionService(mock_nlp_client)


@pytest.fixture
def sample_text():
    """Sample text for testing."""
    return "I am so happy and excited about this amazing project!"


@pytest.fixture
def sample_emotion_result():
    """Sample emotion analysis result."""
    return {
        "top_emotion": "joy",
        "confidence": 0.85,
        "distribution": {
            "joy": 0.85,
            "sadness": 0.05,
            "anger": 0.03,
            "fear": 0.02,
            "disgust": 0.02,
            "neutral": 0.03,
        },
        "source": "mock",
    }
