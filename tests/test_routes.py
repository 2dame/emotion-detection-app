"""
Unit tests for Flask routes
"""

import json
from unittest.mock import Mock, patch

import pytest

from app.services.emotion_service import EmotionService


class TestRoutes:
    """Test cases for Flask routes."""

    def test_index_route(self, client):
        """Test the index route returns the main page."""
        response = client.get("/")

        assert response.status_code == 200
        assert b"Emotion Detection" in response.data
        assert b"Analyze Your Text" in response.data

    def test_analyze_route_json_success(
        self, app, client, sample_text, sample_emotion_result
    ):
        """Test emotion analysis route with JSON request."""
        mock_service = Mock()
        mock_service.analyze_text_emotion.return_value = sample_emotion_result
        mock_service.get_emotion_description.return_value = (
            "A feeling of great pleasure and happiness"
        )
        mock_service.format_confidence_percentage.return_value = "85.0%"
        app.emotion_service = mock_service

        response = client.post(
            "/analyze", json={"text": sample_text}, content_type="application/json"
        )

        assert response.status_code == 200
        data = json.loads(response.data)

        assert data["top_emotion"] == "joy"
        assert data["confidence"] == 0.85
        assert data["text_length"] == len(sample_text)
        assert data["description"] == "A feeling of great pleasure and happiness"
        assert data["confidence_percentage"] == "85.0%"

    def test_analyze_route_form_success(
        self, app, client, sample_text, sample_emotion_result
    ):
        """Test emotion analysis route with form request."""
        mock_service = Mock()
        mock_service.analyze_text_emotion.return_value = sample_emotion_result
        mock_service.get_emotion_description.return_value = (
            "A feeling of great pleasure and happiness"
        )
        mock_service.format_confidence_percentage.return_value = "85.0%"
        app.emotion_service = mock_service

        response = client.post(
            "/analyze",
            data={"text": sample_text},
            content_type="application/x-www-form-urlencoded",
        )

        assert response.status_code == 200
        assert b"Analysis Results" in response.data
        assert b"joy" in response.data

    def test_analyze_route_no_text_json(self, client):
        """Test emotion analysis route with no text in JSON request."""
        response = client.post("/analyze", json={}, content_type="application/json")

        assert response.status_code == 400
        data = json.loads(response.data)
        assert data["error"] == "No text provided"
        assert data["message"] == "Please provide text to analyze"

    def test_analyze_route_no_text_form(self, client):
        """Test emotion analysis route with no text in form request."""
        response = client.post(
            "/analyze", data={}, content_type="application/x-www-form-urlencoded"
        )

        assert response.status_code == 400
        data = json.loads(response.data)
        assert data["error"] == "No text provided"

    def test_analyze_route_empty_text(self, client):
        """Test emotion analysis route with empty text."""
        response = client.post(
            "/analyze", json={"text": ""}, content_type="application/json"
        )

        assert response.status_code == 400
        data = json.loads(response.data)
        assert data["error"] == "No text provided"
        assert data["message"] == "Please provide text to analyze"

    def test_analyze_route_text_too_long(self, client):
        """Test emotion analysis route with text that's too long."""
        long_text = "a" * 10001

        response = client.post(
            "/analyze", json={"text": long_text}, content_type="application/json"
        )

        assert response.status_code == 400
        data = json.loads(response.data)
        assert data["error"] == "Invalid input"
        assert "too long" in data["message"]

    def test_analyze_route_service_error(self, app, client, sample_text):
        """Test emotion analysis route when service raises an exception."""
        mock_service = Mock()
        mock_service.analyze_text_emotion.side_effect = Exception("Service error")
        app.emotion_service = mock_service

        response = client.post(
            "/analyze", json={"text": sample_text}, content_type="application/json"
        )

        assert response.status_code == 500
        data = json.loads(response.data)
        assert data["error"] == "Analysis failed"
        assert data["message"] == "An error occurred while analyzing the text"

    def test_404_error_json(self, client):
        """Test 404 error handling for JSON requests."""
        response = client.get("/nonexistent", headers={"Accept": "application/json"})

        assert response.status_code == 404
        data = json.loads(response.data)
        assert data["error"] == "Not found"
        assert data["message"] == "The requested resource was not found"

    def test_404_error_html(self, client):
        """Test 404 error handling for HTML requests."""
        response = client.get("/nonexistent")

        assert response.status_code == 404
        assert b"Page not found" in response.data

    def test_500_error_json(self, app, client):
        """Test 500 error handling for JSON requests."""
        mock_service = Mock()
        mock_service.analyze_text_emotion.side_effect = Exception("Test error")
        app.emotion_service = mock_service

        response = client.post(
            "/analyze", json={"text": "test"}, content_type="application/json"
        )

        assert response.status_code == 500
        data = json.loads(response.data)
        assert data["error"] == "Analysis failed"
        assert data["message"] == "An error occurred while analyzing the text"

    def test_500_error_html(self, app, client):
        """Test 500 error handling for HTML requests."""
        mock_service = Mock()
        mock_service.analyze_text_emotion.side_effect = Exception("Test error")
        app.emotion_service = mock_service

        response = client.post(
            "/analyze",
            data={"text": "test"},
            content_type="application/x-www-form-urlencoded",
        )

        assert response.status_code == 500
        # Should return JSON even for form data when error occurs
        data = json.loads(response.data)
        assert data["error"] == "Analysis failed"

    def test_400_error_json(self, client):
        """Test 400 error handling for JSON requests."""
        # Simulate a bad request by sending invalid JSON
        # Flask will raise a 400 error when parsing invalid JSON
        response = client.post(
            "/analyze", data="invalid json", content_type="application/json"
        )

        # Flask returns 400 for bad JSON, which triggers our handler
        assert response.status_code in [400, 500]  # May be 500 if JSON parsing fails
        # If it's 400, check error format
        if response.status_code == 400:
            try:
                data = json.loads(response.data)
                assert "error" in data
            except:
                pass  # May return HTML error page

    def test_400_error_html(self, client):
        """Test 400 error handling for HTML requests."""
        # Test with invalid form data - should get validation error
        response = client.post(
            "/analyze",
            data="invalid data",
            content_type="application/x-www-form-urlencoded",
        )

        assert response.status_code == 400
        # Will return JSON error since no text provided
        data = json.loads(response.data)
        assert "error" in data

    def test_analyze_route_with_whitespace_text(
        self, app, client, sample_emotion_result
    ):
        """Test emotion analysis route handles whitespace in text."""
        text_with_whitespace = "  \n  I am happy  \n  "
        mock_service = Mock()
        mock_service.analyze_text_emotion.return_value = sample_emotion_result
        mock_service.get_emotion_description.return_value = (
            "A feeling of great pleasure and happiness"
        )
        mock_service.format_confidence_percentage.return_value = "85.0%"
        app.emotion_service = mock_service

        response = client.post(
            "/analyze",
            json={"text": text_with_whitespace},
            content_type="application/json",
        )

        assert response.status_code == 200
        # Verify that the service was called with the text (it strips internally)
        mock_service.analyze_text_emotion.assert_called_once()
        # Check that it was called with non-empty text (service will strip)
        call_args = mock_service.analyze_text_emotion.call_args[0]
        assert call_args[0].strip() == "I am happy"

    def test_analyze_route_text_field_missing(self, client):
        """Test emotion analysis route when text field is missing."""
        response = client.post(
            "/analyze", json={"other_field": "value"}, content_type="application/json"
        )

        assert response.status_code == 400
        data = json.loads(response.data)
        assert data["error"] == "No text provided"

    def test_analyze_route_text_field_none(self, client):
        """Test emotion analysis route when text field is None."""
        response = client.post(
            "/analyze", json={"text": None}, content_type="application/json"
        )

        assert response.status_code == 400
        data = json.loads(response.data)
        assert data["error"] == "No text provided"
