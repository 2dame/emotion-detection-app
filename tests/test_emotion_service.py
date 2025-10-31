"""
Unit tests for EmotionService
"""

from unittest.mock import Mock, patch

import pytest

from app.nlp_client import WatsonNLPClient
from app.services.emotion_service import EmotionService


class TestEmotionService:
    """Test cases for EmotionService class."""

    def test_init_with_nlp_client(self, mock_nlp_client):
        """Test EmotionService initialization with NLP client."""
        service = EmotionService(mock_nlp_client)
        assert service.nlp_client == mock_nlp_client

    def test_init_without_nlp_client(self):
        """Test EmotionService initialization without NLP client."""
        service = EmotionService()
        assert isinstance(service.nlp_client, WatsonNLPClient)

    def test_analyze_text_emotion_success(
        self, emotion_service, sample_text, sample_emotion_result
    ):
        """Test successful emotion analysis."""
        # Mock the NLP client response
        emotion_service.nlp_client.analyze_emotion = Mock(
            return_value=sample_emotion_result
        )

        result = emotion_service.analyze_text_emotion(sample_text)

        assert result == sample_emotion_result
        emotion_service.nlp_client.analyze_emotion.assert_called_once_with(
            sample_text.strip()
        )

    def test_analyze_text_emotion_empty_text(self, emotion_service):
        """Test emotion analysis with empty text."""
        with pytest.raises(ValueError, match="Text cannot be empty"):
            emotion_service.analyze_text_emotion("")

        with pytest.raises(ValueError, match="Text cannot be empty"):
            emotion_service.analyze_text_emotion("   ")

    def test_analyze_text_emotion_whitespace_only(self, emotion_service):
        """Test emotion analysis with whitespace-only text."""
        with pytest.raises(ValueError, match="Text cannot be empty"):
            emotion_service.analyze_text_emotion("\n\t  \n")

    def test_analyze_text_emotion_too_long(self, emotion_service):
        """Test emotion analysis with text that's too long."""
        long_text = "a" * 10001  # 10,001 characters

        with pytest.raises(ValueError, match="Text is too long"):
            emotion_service.analyze_text_emotion(long_text)

    def test_analyze_text_emotion_strips_whitespace(
        self, emotion_service, sample_emotion_result
    ):
        """Test that emotion analysis strips whitespace from input."""
        text_with_whitespace = "  \n  I am happy  \n  "
        emotion_service.nlp_client.analyze_emotion = Mock(
            return_value=sample_emotion_result
        )

        emotion_service.analyze_text_emotion(text_with_whitespace)

        emotion_service.nlp_client.analyze_emotion.assert_called_once_with("I am happy")

    def test_analyze_text_emotion_nlp_client_error(self, emotion_service, sample_text):
        """Test emotion analysis when NLP client raises an exception."""
        emotion_service.nlp_client.analyze_emotion = Mock(
            side_effect=Exception("API Error")
        )

        with pytest.raises(Exception, match="API Error"):
            emotion_service.analyze_text_emotion(sample_text)

    def test_get_emotion_description_valid_emotions(self, emotion_service):
        """Test getting descriptions for valid emotions."""
        descriptions = {
            "joy": "A feeling of great pleasure and happiness",
            "sadness": "A feeling of sorrow and unhappiness",
            "anger": "A strong feeling of displeasure and hostility",
            "fear": "An unpleasant emotion caused by threat or danger",
            "disgust": "A feeling of revulsion or strong disapproval",
            "neutral": "A balanced emotional state without strong feelings",
        }

        for emotion, expected_description in descriptions.items():
            assert (
                emotion_service.get_emotion_description(emotion) == expected_description
            )

    def test_get_emotion_description_invalid_emotion(self, emotion_service):
        """Test getting description for invalid emotion."""
        assert (
            emotion_service.get_emotion_description("invalid") == "An emotional state"
        )

    def test_format_confidence_percentage(self, emotion_service):
        """Test confidence percentage formatting."""
        test_cases = [
            (0.0, "0.0%"),
            (0.5, "50.0%"),
            (0.85, "85.0%"),
            (1.0, "100.0%"),
            (0.123, "12.3%"),
            (0.999, "99.9%"),
        ]

        for confidence, expected in test_cases:
            assert emotion_service.format_confidence_percentage(confidence) == expected

    def test_format_confidence_percentage_edge_cases(self, emotion_service):
        """Test confidence percentage formatting with edge cases."""
        # Test with very small numbers
        assert emotion_service.format_confidence_percentage(0.001) == "0.1%"
        assert emotion_service.format_confidence_percentage(0.0001) == "0.0%"

        # Test with numbers close to 1
        assert emotion_service.format_confidence_percentage(0.9999) == "100.0%"

    @patch("app.services.emotion_service.logging.getLogger")
    def test_logging_in_analyze_text_emotion(
        self, mock_logger, emotion_service, sample_text, sample_emotion_result
    ):
        """Test that emotion analysis logs appropriate messages."""
        mock_logger_instance = Mock()
        mock_logger.return_value = mock_logger_instance
        emotion_service.logger = mock_logger_instance

        emotion_service.nlp_client.analyze_emotion = Mock(
            return_value=sample_emotion_result
        )

        emotion_service.analyze_text_emotion(sample_text)

        # Check that info logs were called
        assert mock_logger_instance.info.call_count == 2
        mock_logger_instance.info.assert_any_call(
            f"Analyzing emotion for text of length {len(sample_text)}"
        )
        mock_logger_instance.info.assert_any_call(
            f"Analysis completed: {sample_emotion_result['top_emotion']} ({sample_emotion_result['confidence']})"
        )

    @patch("app.services.emotion_service.logging.getLogger")
    def test_logging_error_in_analyze_text_emotion(
        self, mock_logger, emotion_service, sample_text
    ):
        """Test that emotion analysis logs errors appropriately."""
        mock_logger_instance = Mock()
        mock_logger.return_value = mock_logger_instance
        emotion_service.logger = mock_logger_instance

        emotion_service.nlp_client.analyze_emotion = Mock(
            side_effect=Exception("Test error")
        )

        with pytest.raises(Exception):
            emotion_service.analyze_text_emotion(sample_text)

        # Check that error was logged
        mock_logger_instance.error.assert_called_once_with(
            "Error analyzing emotion: Test error"
        )
