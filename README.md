# emotion-detection-app

Flask API that runs text through IBM Watson NLP and returns emotion scores across five dimensions: anger, disgust, fear, joy, and sadness. Identifies the dominant emotion from the input.

## Stack

- **Backend:** Python, Flask
- **NLP:** IBM Watson Natural Language Understanding
- **Testing:** pytest
- **Deploy:** Docker, Gunicorn, Heroku/Render

## Endpoints

```
POST /emotionDetector
Body: { "textToAnalyze": "I love working on this" }

Response:
{
  "anger": 0.008,
  "disgust": 0.003,
  "fear": 0.010,
  "joy": 0.976,
  "sadness": 0.020,
  "dominant_emotion": "joy"
}
```

Error handling: returns 400 with a descriptive message on blank or invalid input.

## Setup

```bash
git clone https://github.com/2dame/emotion-detection-app.git
cd emotion-detection-app
pip install -r requirements.txt
python server.py
```

Requires IBM Watson NLP credentials — set `WATSON_API_KEY` and `WATSON_URL` as environment variables (see `.env.example` if present, or IBM Cloud console).

## Project Structure

```
emotion_detector.py     # Watson NLP wrapper, returns structured emotion data
server.py               # Flask app, route definitions, error handling
test_emotion_detector.py  # Unit tests for detection logic
```

## Notes

Built during IBM Full Stack Developer certification. Focus was clean API design, proper error handling, and unit test coverage — not just getting the NLP call to return a response.
