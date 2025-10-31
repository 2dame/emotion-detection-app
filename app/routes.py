"""
Flask Routes for Emotion Detection App
"""

from flask import current_app, jsonify, render_template, request

from .nlp_client import WatsonNLPClient
from .services.emotion_service import EmotionService


def register_routes(app):  # noqa: C901
    """Register all application routes."""

    # Initialize services - store on app for testability
    if not hasattr(app, "emotion_service"):
        nlp_client = WatsonNLPClient(
            url=app.config.get("WATSON_URL"), api_key=app.config.get("WATSON_API_KEY")
        )
        app.emotion_service = EmotionService(nlp_client)

    @app.route("/")
    def index():
        """Render the main page."""
        return render_template("index.html")

    @app.route("/analyze", methods=["POST"])
    def analyze_emotion():
        """
        Analyze emotion in submitted text.

        Accepts JSON or form data with 'text' field.
        Returns JSON response with emotion analysis results.
        """
        try:
            # Get text from request
            if request.is_json:
                data = request.get_json()
                text = data.get("text", "") if data else ""
            else:
                text = request.form.get("text", "")

            # Validate text before processing
            if not text or not text.strip():
                return (
                    jsonify(
                        {
                            "error": "No text provided",
                            "message": "Please provide text to analyze",
                        }
                    ),
                    400,
                )

            # Analyze emotion
            result = app.emotion_service.analyze_text_emotion(text)

            # Add additional metadata
            result["text_length"] = len(text)
            result["description"] = app.emotion_service.get_emotion_description(
                result["top_emotion"]
            )
            result[
                "confidence_percentage"
            ] = app.emotion_service.format_confidence_percentage(result["confidence"])

            # Return JSON response
            if request.is_json:
                return jsonify(result)
            else:
                # Render result page for form submissions
                return render_template("result.html", text=text, result=result)

        except ValueError as e:
            current_app.logger.warning(f"Validation error: {e}")
            return jsonify({"error": "Invalid input", "message": str(e)}), 400

        except Exception as e:
            current_app.logger.error(f"Analysis error: {e}")
            return (
                jsonify(
                    {
                        "error": "Analysis failed",
                        "message": "An error occurred while analyzing the text",
                    }
                ),
                500,
            )

    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        # Check if client wants JSON (via Accept header or Content-Type)
        wants_json = request.is_json or request.headers.get("Accept", "").startswith(
            "application/json"
        )
        if wants_json:
            return (
                jsonify(
                    {
                        "error": "Not found",
                        "message": "The requested resource was not found",
                    }
                ),
                404,
            )
        return (
            render_template(
                "error.html", error_code=404, error_message="Page not found"
            ),
            404,
        )

    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        current_app.logger.error(f"Internal error: {error}")
        if request.is_json:
            return (
                jsonify(
                    {
                        "error": "Internal server error",
                        "message": "An unexpected error occurred",
                    }
                ),
                500,
            )
        return (
            render_template(
                "error.html", error_code=500, error_message="Internal server error"
            ),
            500,
        )

    @app.errorhandler(400)
    def bad_request(error):
        """Handle 400 errors."""
        if request.is_json:
            return (
                jsonify({"error": "Bad request", "message": "The request was invalid"}),
                400,
            )
        return (
            render_template("error.html", error_code=400, error_message="Bad request"),
            400,
        )
