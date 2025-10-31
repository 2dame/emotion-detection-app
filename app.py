"""
Emotion Detection App - Main Application Entry Point
IBM AI Engineering Professional Certificate Final Project
"""

from app import create_app

# Create Flask application instance
app = create_app()

if __name__ == '__main__':
    # Run the application in development mode
    app.run(debug=True, host='0.0.0.0', port=5000)
