# Insighta - Emotion-Based Content Recommendation API

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg?style=flat-square)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green.svg?style=flat-square)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg?style=flat-square)](#)

_An intelligent AI-powered system that analyzes emotional tone in text and provides personalized content recommendations along with detailed emotional trend analysis._

[Features](#-features) • [Getting Started](#-getting-started) • [API Docs](#-api-endpoints) • [Contributing](#-contributing)

</div>

---

## Overview

Insighta is a sophisticated backend system designed to understand user emotions through natural language processing and machine learning. It leverages a trained Random Forest classifier to detect emotions from text and recommends relevant content (books and articles) based on the detected emotional state. Additionally, it provides comprehensive daily emotion reports for emotional trend analysis.

### Key Use Cases

- **Personal Wellness Tracking** - Monitor emotional patterns and trends over time
- **Personalized Content Discovery** - Get book and article recommendations based on current emotional state
- **Emotional Intelligence Insights** - Understand emotional distribution in large text datasets
- **Sentiment-Driven Content Curation** - Curate content libraries based on emotional impact

## Features

- **Emotion Detection** - Trained Random Forest classifier for accurate emotion prediction (6+ emotion categories)
- **Content Recommendation** - Personalized book and article suggestions based on detected emotion
- **Daily Emotion Report** - Summarizes emotional trends, generates statistical insights, and identifies emotional patterns
- **Text Processing Pipeline** - Automated cleaning, lemmatization, stopword removal, and TF-IDF vectorization
- **FastAPI Backend** - High-performance REST API with automatic OpenAPI documentation and Swagger UI
- **Modular Architecture** - Clean separation of concerns for easy maintenance, testing, and scalability
- **Batch Processing** - Process multiple texts efficiently with async endpoints
- **Model Caching** - Pre-loaded ML models for sub-millisecond inference

## Table of Contents

- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [API Endpoints](#-api-endpoints)
- [How It Works](#-how-it-works)
- [Data Structure](#-data-structure)
- [Development](#-development)
- [Performance Tips](#-performance-tips)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)

## Project Structure

```
Insighta/
├── app/                              # Main application package
│   ├── main.py                       # FastAPI app entry point
│   ├── config.py                     # Configuration & environment settings
│   ├── core/                         # Core application modules
│   │   ├── models.py                # Pydantic request/response models
│   │   └── constants.py             # Application constants
│   ├── ml/                           # Machine learning modules
│   │   ├── preprocessing.py         # Text preprocessing & lemmatization
│   │   ├── model_utils.py           # Emotion prediction & model management
│   │   └── recommender.py           # Content recommendation engine
│   ├── api/                          # API routes & endpoints
│   │   └── v1/
│   │       └── endpoints/
│   │           ├── emotions.py       # Emotion prediction endpoints
│   │           ├── recommendations.py# Content recommendation endpoints
│   │           └── reports.py        # Daily report endpoints
│   └── reports/                      # Report generation
│       └── daily_emotion_report.py   # Daily report generator
├── data/                             # Data directory
│   ├── raw/                         # Original data files
│   │   ├── articles.csv
│   │   └── books.csv
│   └── processed/                   # Processed & classified data
│       ├── classified_articles.csv
│       ├── classified_books.csv
│       └── combined_emotion.csv
├── models/                           # Trained ML models
│   ├── random_forest_model.pkl       # Pre-trained emotion classifier
│   ├── tfidf_vectorizer.pkl          # Fitted TF-IDF vectorizer
│   └── label_encoder.pkl             # Emotion label encoder
├── notebooks/                        # Jupyter notebooks for experimentation
│   └── recommed_sys.ipynb
├── tests/                            # Test suite
│   ├── conftest.py
│   └── test_*.py
├── logs/                             # Application logs
├── requirements.txt                  # Python dependencies
├── .env.example                      # Environment variables template
├── .gitignore
├── README.md                         # This file
└── pyproject.toml                    # Python project configuration
```

## Installation

### Prerequisites

- **Python**: 3.9 or higher
- **pip** or **conda** package manager
- **Git** (for cloning the repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/AhmedElgabrey/Insighta.git
cd Insighta
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables

```bash
cp .env.example .env
# Edit .env with your preferred settings
```

### Step 4: Verify Installation

Ensure the following directories and files exist:

```
✓ models/
  ├── random_forest_model.pkl
  ├── tfidf_vectorizer.pkl
  └── label_encoder.pkl

✓ data/
  ├── raw/
  │   ├── articles.csv
  │   └── books.csv
  └── processed/
      ├── classified_articles.csv
      ├── classified_books.csv
      └── combined_emotion.csv
```

If any files are missing, they can be generated from the Jupyter notebook: `notebooks/recommed_sys.ipynb`

## Quick Start

### Running the API Server

```bash
# Development mode (with auto-reload and debug info)
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### The API will be available at:

> - **Base URL**: `http://localhost:8000`
> - **Swagger UI**: `http://localhost:8000/docs`
> - **ReDoc**: `http://localhost:8000/redoc`

### First Request Example

**Using CURL:**

```bash
# Predict emotion from text
curl -X POST "http://localhost:8000/api/v1/emotions/predict" \
  -H "Content-Type: application/json" \
  -d '{"text": "I am very excited about this new opportunity!"}'
```

**Using Python requests:**

```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/emotions/predict",
    json={"text": "I am very excited about this new opportunity!"}
)

print(response.json())
# Output: {"emotion": "joy"}
```

### Troubleshooting Installation Issues

| Issue                        | Solution                                                                                                     |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Models not found**         | Verify files exist in `models/` directory: `ls models/` (or `dir models\` on Windows)                        |
| **Data files missing**       | Ensure CSV files are in `data/processed/` directory                                                          |
| **Port 8000 in use**         | Use a different port: `uvicorn app.main:app --reload --port 8001`                                            |
| **Import errors**            | Ensure virtual environment is activated and dependencies installed                                           |
| **NLTK data missing**        | Run: `python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"` |
| **Permission denied (Unix)** | Make scripts executable: `chmod +x scripts/*.sh`                                                             |

---

## API Endpoints

### Health & Status

### Emotion Prediction

**Endpoints:**

> - `GET /api/v1/emotions/predict?text=<text>`
> - `POST /api/v1/emotions/predict`

Predicts the emotion category from the provided text.

**Request (POST):**

```json
{
  "text": "I am very happy today!"
}
```

**Response:**

```json
{
  "emotion": "joy",
  "confidence": 0.92
}
```

**cURL Example:**

```bash
curl -X POST "http://localhost:8000/api/v1/emotions/predict" \
  -H "Content-Type: application/json" \
  -d '{"text":"I am very happy today!"}'
```

---

### Content Recommendation

**Endpoint:** `POST /api/v1/recommendations/`

Recommends books and articles based on the detected emotion from the input text.

**Request:**

```json
{
  "text": "I feel nervous about the presentation",
  "top_n": 5
}
```

**Response:**

```json
{
  "emotion": "fear",
  "books": [
    {
      "title": "Feel the Fear and Do It Anyway",
      "author": "Susan Jeffers",
      "emotion": "fear"
    }
  ],
  "articles": [
    {
      "title": "Managing Presentation Anxiety",
      "source": "Psychology Today",
      "emotion": "fear"
    }
  ]
}
```

---

### Daily Emotion Report

**Endpoint:** `POST /api/v1/reports/daily-emotion`

Analyzes multiple texts and generates a comprehensive emotion report with trends and recommendations.

**Request:**

```json
{
  "posts": [
    "Had a great day today!",
    "Feeling a bit sad",
    "Excited about tomorrow!"
  ]
}
```

**Response:**

```json
{
  "date": "2026-05-12",
  "total_posts": 3,
  "emotion_distribution": {
    "joy": 66.67,
    "sadness": 33.33
  },
  "top_negative_posts": [
    {
      "text": "Feeling a bit sad",
      "emotion": "sadness"
    }
  ],
  "recommendations": {
    "books": [...],
    "articles": [...]
  }
}
```

---

## How It Works

The Insighta pipeline processes text through multiple stages to deliver emotion-aware recommendations:

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Text Input                                               │
│    Raw user-provided text                                  │
└──────────────────┬──────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. Text Preprocessing                                       │
│    • Lowercase conversion                                  │
│    • Punctuation removal                                  │
│    • Tokenization                                         │
│    • Stopword removal                                     │
│    • Lemmatization                                        │
└──────────────────┬──────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. Feature Extraction (TF-IDF)                              │
│    Converts text into numerical vectors                    │
└──────────────────┬──────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. Emotion Prediction                                       │
│    Random Forest Classifier predicts emotion category      │
└──────────────────┬──────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. Content Recommendation                                   │
│    Maps emotion to relevant books/articles                │
└──────────────────┬──────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. Response                                                 │
│    Returns emotion, confidence, and recommendations        │
└─────────────────────────────────────────────────────────────┘
```

### ML Pipeline Details

- **Preprocessing**: Uses NLTK for tokenization and lemmatization
- **Vectorization**: TF-IDF (Term Frequency-Inverse Document Frequency) for feature extraction
- **Classification**: Random Forest with 100 estimators for robust emotion prediction
- **Recommendation Mapping**: Content tagged with emotions during preprocessing phase

---

## Data Structure

### Input Data Format

**Raw Data Files** (`data/raw/`):

- `articles.csv` - Columns: [title, content, url]
- `books.csv` - Columns: [title, author, description]

**Processed Data Files** (`data/processed/`):

- `classified_articles.csv` - Columns: [title, content, url, **emotion**]
- `classified_books.csv` - Columns: [title, author, description, **emotion**]
- `combined_emotion.csv` - Merged dataset with emotion labels

### Supported Emotions

The system classifies text into the following emotion categories:

- **Joy** - Happiness, satisfaction, excitement
- **Sadness** - Sorrow, depression, disappointment
- **Anger** - Fury, irritation, frustration
- **Fear** - Anxiety, worry, nervousness
- **Neutral** - Objective, factual, unemotional
- **Surprise** - Astonishment, wonder, shock

---

````

### Project Dependencies

All dependencies are listed in `requirements.txt`:

| Package       | Version | Purpose               |
| ------------- | ------- | --------------------- |
| fastapi       | 0.135.1 | Web framework         |
| uvicorn       | 0.41.0  | ASGI server           |
| pydantic      | 2.13.3  | Data validation       |
| scikit-learn  | 1.8.0   | ML algorithms         |
| nltk          | 3.9.4   | NLP toolkit           |
| pandas        | 3.0.1   | Data processing       |
| numpy         | 2.4.2   | Numerical computing   |
| python-dotenv | 1.2.2   | Environment variables |

---

## Configuration

Environment variables can be configured in the `.env` file:

```env
# Debug Mode
DEBUG=False

# Server
HOST=0.0.0.0
PORT=8000

# CORS
ALLOWED_HOSTS=*
ALLOWED_ORIGINS=["http://localhost:3000", "http://localhost:8000"]

# Recommendations
TOP_RECOMMENDATIONS=5
MIN_CONFIDENCE=0.5

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/app.log
````

All configuration is centralized in [app/config.py](app/config.py).

---

## Performance Tips

1. **Model Caching**
   - Models are loaded once on startup and cached as singletons
   - Sub-millisecond inference time after first request

2. **Data Caching**
   - CSV files are cached after first read
   - Subsequent requests use in-memory data

3. **Vectorization**
   - Pre-computed TF-IDF vectors stored in memory
   - Eliminates re-vectorization for repeated content

4. **Async Endpoints**
   - FastAPI async support for concurrent requests
   - Handle multiple predictions simultaneously

5. **Batch Processing**
   - Daily Report endpoint processes multiple texts in single request
   - More efficient than individual API calls

### Optimization Checklist

- [ ] Enable production mode for deployment
- [ ] Use connection pooling for database (if added)
- [ ] Implement response caching for repeated queries
- [ ] Monitor memory usage with large datasets
- [ ] Consider implementing model quantization for faster inference

---

## Troubleshooting

### Common Issues & Solutions

**1. Models not found**

```bash
Error: FileNotFoundError: models/random_forest_model.pkl not found
```

**Solution:** Ensure model files exist in `models/` directory:

```bash
ls models/  # macOS/Linux
dir models\ # Windows
```

**2. NLTK data not downloaded**

```bash
Error: LookupError: Resource punkt not found
```

**Solution:** Download required NLTK data:

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

**3. Port already in use**

```bash
Error: Address already in use
```

**Solution:** Run on a different port:

```bash
uvicorn app.main:app --reload --port 8001
```

**4. Module import errors**

```bash
Error: ModuleNotFoundError: No module named 'app'
```

**Solution:** Ensure you're in the project root directory:

```bash
cd /path/to/Insighta
```

**5. Data files missing**

```bash
Error: FileNotFoundError: data/processed/classified_articles.csv not found
```

**Solution:** Generate data files using the Jupyter notebook:

```bash
jupyter notebook notebooks/recommed_sys.ipynb
```

### Debug Mode

Enable detailed logging for troubleshooting:

```env
# .env
DEBUG=True
LOG_LEVEL=DEBUG
```

Then check logs:

```bash
tail -f logs/app.log
```

---

## Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the repository**

   ```bash
   git clone https://github.com/AhmedElgabrey/Insighta.git
   cd Insighta
   ```

2. **Create a feature branch**

   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes and commit**

   ```bash
   git add .
   git commit -m "Add your feature description"
   ```

4. **Push to your fork**

   ```bash
   git push origin feature/your-feature-name
   ```

5. **Submit a Pull Request**
   - Describe your changes clearly
   - Reference related issues
   - Ensure tests pass: `pytest`

### Development Guidelines

- Follow PEP 8 style guide
- Write tests for new features
- Update documentation accordingly
- Use meaningful commit messages
- Keep pull requests focused on a single feature

---

## License

Copyright (c) 2026 Ahmed Salah

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

## The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

## Contact & Support

**Author:** Ahmed Elgabrey

- **GitHub**: [@AhmedElgabrey](https://github.com/AhmedElgabrey)
- **Email**: [ahmedsalah6929@gmail.com](mailto:your-email@example.com)

### Getting Help

- **Documentation**: Check the [API Docs](http://localhost:8000/docs) (after running the server)
- **Issues**: [GitHub Issues](https://github.com/AhmedElgabrey/Insighta/issues)
- **Discussions**: [GitHub Discussions](https://github.com/AhmedElgabrey/Insighta/discussions)

---

## Acknowledgments

- **FastAPI** - Modern web framework for building APIs
- **scikit-learn** - Machine learning library
- **NLTK** - Natural Language Toolkit
- **Pandas** - Data manipulation library
- **Random Forest** - Classification algorithm

---

## Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [scikit-learn Documentation](https://scikit-learn.org/)
- [NLTK Documentation](https://www.nltk.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Uvicorn Documentation](https://www.uvicorn.org/)

---

<div align="center">

**Made with by Ahmed Elgabrey**

If you find this project helpful, please consider giving it a star!

</div>
