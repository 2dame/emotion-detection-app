# IBM Emotion Detection App (Watson NLP)

A Flask-based web application that analyzes text input and detects emotions using IBM Watson NLP services. This project is part of the IBM Full-Stack Developer Coursera Capstone.

## 🎯 Project Overview

This application provides an API endpoint that accepts text input and returns emotion scores for five emotions:
- **Anger**
- **Disgust**
- **Fear**
- **Joy**
- **Sadness**

The API also identifies the **dominant emotion** from the input text.

## 📁 Project Structure

```
emotion_detection_app/
│
├── emotion_detector.py       # Core emotion detection logic
├── __init__.py                # Package initialization
├── server.py                  # Flask server with API routes
├── test_emotion_detector.py   # Pytest test suite
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Clone or download this repository**

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up Watson API credentials (optional)**
   - If you have IBM Watson API credentials, set them as environment variables:
     ```bash
     export WATSON_API_KEY=your_api_key_here
     export WATSON_NLP_URL=your_watson_url_here
     ```
   - If not set, the app will use mock emotion detection logic.

## 🏃 Running the Application

### Start the Flask Server

```bash
python server.py
```

The server will start on `http://localhost:5000`

### API Endpoints

#### 1. Root Endpoint
- **URL**: `/`
- **Method**: GET
- **Response**: `"Emotion Detector running."`

#### 2. Emotion Detection Endpoint
- **URL**: `/emotionDetector`
- **Method**: POST
- **Content-Type**: `application/x-www-form-urlencoded`
- **Parameters**:
  - `text` (required): The text to analyze for emotions

**Example Request:**
```bash
curl -X POST http://localhost:5000/emotionDetector \
  -d "text=I am so happy and excited today!"
```

**Example Response:**
```json
{
  "anger": 0.0,
  "disgust": 0.0,
  "fear": 0.0,
  "joy": 0.85,
  "sadness": 0.0,
  "dominant_emotion": "joy"
}
```

**Error Response (Empty Text):**
```json
{
  "error": "Invalid text! Please try again."
}
```
Status Code: 400

## 🧪 Testing

### Run All Tests

```bash
pytest -v
```

### Run Tests with Coverage

```bash
pytest --cov=emotion_detector --cov-report=html
```

### Test Cases Covered

- Happy text detection
- Sad text detection
- Angry text detection
- Fearful text detection
- Neutral text handling
- Empty string validation
- Whitespace-only validation
- Response structure validation

## 🔍 Code Quality

### Run Pylint

```bash
pylint server.py emotion_detector.py
```

**Expected Score**: ≥ 8.0/10

### Fix Common Issues

If pylint reports issues, review and fix:
- Missing docstrings
- Line length violations
- Unused imports
- Code style inconsistencies

## 📸 Coursera Capstone Screenshots Guide

### Task 1: Project Structure
**Screenshot**: File explorer showing all 6 required files in the project directory.

### Task 2: Running the Server
**Command**: `python server.py`
**Screenshot**: Terminal showing "Running on http://0.0.0.0:5000"

### Task 3: Root Endpoint Test
**Command**: `curl http://localhost:5000/` or browser visit
**Screenshot**: Response showing "Emotion Detector running."

### Task 4: Emotion Detection - Happy Text
**Command**: 
```bash
curl -X POST http://localhost:5000/emotionDetector -d "text=I am so happy!"
```
**Screenshot**: JSON response with emotion scores, joy should be dominant.

### Task 5: Emotion Detection - Sad Text
**Command**: 
```bash
curl -X POST http://localhost:5000/emotionDetector -d "text=I feel sad and depressed."
```
**Screenshot**: JSON response with sadness as dominant emotion.

### Task 6: Empty Text Error Handling
**Command**: 
```bash
curl -X POST http://localhost:5000/emotionDetector -d "text="
```
**Screenshot**: 400 status code with error JSON message.

### Task 7: Running Tests
**Command**: `pytest -v`
**Screenshot**: All tests passing with green checkmarks.

### Task 8: Pylint Score
**Command**: `pylint server.py emotion_detector.py`
**Screenshot**: Final score showing ≥ 8.0/10

## 🛠️ Development

### Adding New Features

1. Add new functions to `emotion_detector.py`
2. Create corresponding routes in `server.py`
3. Write tests in `test_emotion_detector.py`
4. Run tests and linting before committing

### Code Style

- Follow PEP 8 style guide
- Use type hints where possible
- Include docstrings for all functions
- Keep functions under 50 lines when possible

## 📝 License

This project is part of the IBM Full-Stack Developer Coursera Specialization.

## 👤 Author

Created for IBM Full-Stack Developer Coursera Capstone Project.

## 🙏 Acknowledgments

- IBM Watson NLP Services
- Coursera IBM Full-Stack Developer Specialization
