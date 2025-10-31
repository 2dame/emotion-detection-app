"""
IBM Watson NLP Client for Emotion Detection
"""

import logging
from typing import Any, Dict, Optional

from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_watson import NaturalLanguageUnderstandingV1
from ibm_watson.natural_language_understanding_v1 import EmotionOptions, Features


class WatsonNLPClient:
    """Client for IBM Watson Natural Language Understanding API."""

    def __init__(self, url: Optional[str] = None, api_key: Optional[str] = None):
        """
        Initialize Watson NLP client.

        Args:
            url: Watson service URL
            api_key: Watson API key
        """
        self.url = url
        self.api_key = api_key
        self.client = None
        self.logger = logging.getLogger(__name__)

        if url and api_key:
            try:
                self._initialize_client()
            except Exception as e:
                self.logger.warning(f"Failed to initialize Watson client: {e}")
                self.client = None

    def _initialize_client(self):
        """Initialize the Watson NLP client."""
        authenticator = IAMAuthenticator(self.api_key)
        self.client = NaturalLanguageUnderstandingV1(
            version="2022-04-07", authenticator=authenticator
        )
        self.client.set_service_url(self.url)

    def analyze_emotion(self, text: str) -> Dict[str, Any]:
        """
        Analyze emotion in the given text.

        Args:
            text: Text to analyze

        Returns:
            Dictionary containing emotion analysis results
        """
        if not self.client:
            return self._get_mock_response(text)

        try:
            response = self.client.analyze(
                text=text, features=Features(emotion=EmotionOptions())
            ).get_result()

            return self._process_watson_response(response)

        except Exception as e:
            self.logger.error(f"Watson API error: {e}")
            return self._get_mock_response(text)

    def _process_watson_response(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process Watson API response into standardized format.

        Args:
            response: Raw Watson API response

        Returns:
            Processed emotion analysis results
        """
        emotions = response.get("emotion", {}).get("document", {}).get("emotion", {})

        if not emotions:
            return self._get_mock_response("")

        # Find the emotion with highest score
        top_emotion = max(emotions.items(), key=lambda x: x[1])

        return {
            "top_emotion": top_emotion[0],
            "confidence": round(top_emotion[1], 3),
            "distribution": {k: round(v, 3) for k, v in emotions.items()},
            "source": "watson",
        }

    def _get_mock_response(self, text: str) -> Dict[str, Any]:
        """
        Generate mock emotion analysis response.

        Args:
            text: Input text (used for basic sentiment analysis)

        Returns:
            Mock emotion analysis results
        """
        # Simple mock based on text content
        text_lower = text.lower()

        # Basic sentiment analysis
        positive_words = [
            "happy",
            "joy",
            "excited",
            "great",
            "wonderful",
            "amazing",
            "love",
            "beautiful",
        ]
        negative_words = [
            "sad",
            "angry",
            "frustrated",
            "terrible",
            "awful",
            "hate",
            "disappointed",
            "worried",
        ]

        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)

        if positive_count > negative_count:
            top_emotion = "joy"
            confidence = min(0.8 + (positive_count * 0.05), 0.95)
        elif negative_count > positive_count:
            top_emotion = "sadness"
            confidence = min(0.8 + (negative_count * 0.05), 0.95)
        else:
            top_emotion = "neutral"
            confidence = 0.5

        # Generate mock distribution
        distribution = {
            "joy": 0.1,
            "sadness": 0.1,
            "anger": 0.1,
            "fear": 0.1,
            "disgust": 0.1,
            "neutral": 0.1,
        }

        distribution[top_emotion] = confidence
        remaining = (1 - confidence) / 5
        for emotion in distribution:
            if emotion != top_emotion:
                distribution[emotion] = round(remaining, 3)

        return {
            "top_emotion": top_emotion,
            "confidence": round(confidence, 3),
            "distribution": distribution,
            "source": "mock",
        }
