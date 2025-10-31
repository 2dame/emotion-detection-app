"""
Emotion Service - Business logic layer for emotion analysis
"""

import logging
from typing import Any, Dict, Optional

from ..nlp_client import WatsonNLPClient


class EmotionService:
    """Service class for emotion analysis operations."""

    def __init__(self, nlp_client: Optional[WatsonNLPClient] = None):
        """
        Initialize emotion service.

        Args:
            nlp_client: Watson NLP client instance
        """
        self.nlp_client = nlp_client or WatsonNLPClient()
        self.logger = logging.getLogger(__name__)

    def analyze_text_emotion(self, text: str) -> Dict[str, Any]:
        """
        Analyze emotion in the given text.

        Args:
            text: Text to analyze

        Returns:
            Dictionary containing emotion analysis results

        Raises:
            ValueError: If text is empty or too long
        """
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")

        if len(text) > 10000:  # 10KB limit
            raise ValueError("Text is too long (max 10,000 characters)")

        self.logger.info(f"Analyzing emotion for text of length {len(text)}")

        try:
            result = self.nlp_client.analyze_emotion(text.strip())
            self.logger.info(
                f"Analysis completed: {result['top_emotion']} ({result['confidence']})"
            )
            return result

        except Exception as e:
            self.logger.error(f"Error analyzing emotion: {e}")
            raise

    def get_emotion_description(self, emotion: str) -> str:
        """
        Get human-readable description for emotion.

        Args:
            emotion: Emotion name

        Returns:
            Description of the emotion
        """
        descriptions = {
            "joy": "A feeling of great pleasure and happiness",
            "sadness": "A feeling of sorrow and unhappiness",
            "anger": "A strong feeling of displeasure and hostility",
            "fear": "An unpleasant emotion caused by threat or danger",
            "disgust": "A feeling of revulsion or strong disapproval",
            "neutral": "A balanced emotional state without strong feelings",
        }

        return descriptions.get(emotion, "An emotional state")

    def format_confidence_percentage(self, confidence: float) -> str:
        """
        Format confidence as percentage string.

        Args:
            confidence: Confidence value (0.0 to 1.0)

        Returns:
            Formatted percentage string
        """
        return f"{confidence * 100:.1f}%"
