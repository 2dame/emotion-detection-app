"""
Flask server for IBM Watson Emotion Detection API
"""

from flask import Flask, request, jsonify
from emotion_detector import emotion_detector

app = Flask(__name__)


@app.route('/')
def index():
    """
    Root endpoint that returns a simple status message.
    
    Returns:
        str: Status message indicating the server is running
    """
    return "Emotion Detector running."


@app.route('/emotionDetector', methods=['POST'])
def emotion_detector_route():
    """
    POST endpoint that accepts text input and returns emotion analysis.
    
    Expected form data:
        - text: string to analyze for emotions
    
    Returns:
        JSON response with emotion scores and dominant emotion
        
    Status Codes:
        200: Success
        400: Bad request (empty or invalid input)
        500: Server error
    """
    try:
        # Get text from form data
        text = request.form.get('text', '').strip()

        # Validate input
        if not text:
            return jsonify({
                'error': 'Invalid text! Please try again.'
            }), 400

        # Call emotion detector
        result = emotion_detector(text)

        return jsonify(result), 200

    except ValueError as e:
        return jsonify({
            'error': str(e)
        }), 400

    except (TypeError, AttributeError) as e:
        return jsonify({
            'error': f'Server error: {str(e)}'
        }), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
