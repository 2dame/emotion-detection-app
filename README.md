# Emotion Detection App

A production-ready Flask web application that performs emotion analysis using IBM Watson Natural Language Understanding. This project is suitable for IBM AI Engineering and IBM Full Stack Developer certificate submissions.

## Features

- Real-time emotion analysis of input text (joy, sadness, anger, fear, disgust, neutral)
- IBM Watson NLU integration with safe mock fallback for local/dev
- Modern responsive UI with clean templates and custom CSS
- Production-minded: error handling, logging, Docker/Heroku config
- Tests with pytest and coverage targets
- Code quality via black, isort, flake8

## Architecture

```
emotion-detection-app/
  app/                    # Main application package
    __init__.py          # Flask app factory
    config.py            # Configuration management
    nlp_client.py        # IBM Watson NLP client (with mock fallback)
    routes.py            # Flask routes and error handlers
    services/
      emotion_service.py # Business logic layer
    templates/           # Jinja2 templates (base/index/result/error)
    static/
      styles.css         # Custom CSS
  tests/                 # Test suite
  scripts/               # Dev helpers (Windows + Unix)
  requirements.txt       # Python dependencies
  pyproject.toml         # Project/test/lint/format config
  Dockerfile             # Container configuration
  Procfile               # Heroku deployment
  README.md              # This file
```

## Quick Start

### Prerequisites

- Python 3.10 or higher (3.10–3.12 recommended)
- Git

### One-Command Setup

- Windows (PowerShell/CMD): run `scripts\run_local.bat`
- macOS/Linux: run `bash scripts/run_local.sh`

This will create a venv, install dependencies, run quality checks, run tests, and start the app.

Open your browser to `http://localhost:5000`.

### Manual Setup

```bash
# Create virtual environment
python3 -m venv venv
# Windows: venv\Scripts\activate
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Run tests
pytest tests/ -v

# Start the application
export FLASK_APP=app
export FLASK_ENV=development
python -m flask run --host 0.0.0.0 --port 5000
```

## Configuration

Create a `.env` file in the project root:

```env
# Flask Configuration
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
FLASK_DEBUG=True

# IBM Watson NLP Configuration (Optional)
WATSON_URL=https://api.us-south.natural-language-understanding.watson.cloud.ibm.com/instances/YOUR_INSTANCE_ID
WATSON_API_KEY=your_api_key_here

# Logging
LOG_LEVEL=INFO
```

IBM Watson setup is optional. Without credentials, the app uses a deterministic mock response suitable for development and testing.

## API Usage

Analyze Emotion (POST `/analyze`)

Request (JSON):

```json
{
  "text": "I am so excited about this amazing project!"
}
```

Response (JSON):

```json
{
  "top_emotion": "joy",
  "confidence": 0.85,
  "distribution": { "joy": 0.85, "sadness": 0.05, "anger": 0.03, "fear": 0.02, "disgust": 0.02, "neutral": 0.03 },
  "source": "watson",
  "text_length": 42,
  "description": "A feeling of great pleasure and happiness",
  "confidence_percentage": "85.0%"
}
```

Form submissions are also supported and will render an HTML result page.

## Deployment

### Heroku

1. `heroku create your-app-name`
2. Set environment variables: `SECRET_KEY`, `WATSON_URL`, `WATSON_API_KEY`
3. Deploy: `git push heroku main`

### Docker

```bash
docker build -t emotion-detection-app .
docker run -p 8000:8000 -e SECRET_KEY=your-key emotion-detection-app
```

### Local Production

```bash
pip install gunicorn
gunicorn --bind 0.0.0.0:8000 --workers 4 app:app
```

## Development

```bash
# Format
black app/ tests/ --line-length 88

# Sort imports
isort app/ tests/ --profile black

# Lint
flake8 app/ tests/ --max-line-length=88
```

## IBM Grading Checklist

- [x] Python 3.10+
- [x] Modular Flask backend with proper structure
- [x] HTML/CSS frontend with templates and styling
- [x] Error handling for 400/404/500
- [x] Unit tests with high coverage
- [x] One-command run scripts (Windows + Unix)
- [x] Linting/formatting configured
- [x] Deployment configs (Dockerfile, Procfile, runtime.txt)
- [x] MIT License included
- [x] IBM Watson integration with mock fallback

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make changes and add tests
4. Run tests: `pytest tests/ -v`
5. Run quality checks
6. Commit and push; open a PR

## License

MIT License — see `LICENSE`.

## Acknowledgments

- IBM Watson Natural Language Understanding API
- Flask web framework
- Bootstrap 5
- IBM AI Engineering / Full Stack Developer Certificate program

## Support

Open an issue with details and reproduction steps.

---

Built for the IBM AI Engineering / Full Stack Developer Certificate capstone.

