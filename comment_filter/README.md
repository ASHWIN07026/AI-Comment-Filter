# AI-Powered Real-Time Comment Filter

A comprehensive system that detects and filters toxic comments in real-time using machine learning.

## 🎯 Features

- **Real-Time Toxic Detection**: Instantly analyzes comments for toxic content
- **Machine Learning Model**: Uses scikit-learn Random Forest classifier with TF-IDF vectorization
- **Batch Processing**: Filter multiple comments at once
- **Admin Moderation Panel**: Secure dashboard for managing flagged comments
- **Analytics Dashboard**: Real-time statistics and insights
- **Clean UI**: Modern, responsive user interface
- **Model Training**: Capability to retrain the model with new data
- **Comment History**: Track all filtered comments with detailed metadata

## 📋 Tech Stack

- **Backend**: Python, Flask, scikit-learn
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **ML**: Python, NumPy, Pandas, scikit-learn
- **Database**: In-memory store (easily replaceable with SQLAlchemy)
- **API**: RESTful JSON endpoints with CORS support

## 🏗️ Project Structure

```
comment_filter/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── config.py              # Configuration settings
│   ├── requirements.txt       # Python dependencies
│   ├── models/
│   │   └── toxic_detector.py  # ML model for toxicity detection
│   ├── routes/
│   │   ├── comments.py        # Comment filtering endpoints
│   │   └── admin.py           # Admin moderation endpoints
│   └── utils/
│       └── ml_pipeline.py     # Text preprocessing and analysis
├── frontend/
│   ├── index.html             # Main user interface
│   ├── admin.html             # Admin moderation panel
│   ├── css/
│   │   └── style.css          # Styling for both pages
│   └── js/
│       ├── main.js            # User interface logic
│       └── admin.js           # Admin panel logic
├── data/
│   └── toxic_comments.csv     # Sample training data (optional)
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone/Navigate to the project**:
   ```bash
   cd comment_filter
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r backend/requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and update values if needed
   ```

5. **Run the Flask application**:
   ```bash
   cd backend
   python app.py
   ```

6. **Access the application**:
   - User Interface: http://localhost:5000
   - Admin Panel: http://localhost:5000/admin

## 📖 Usage

### User Interface (Filter Comments)

1. Open http://localhost:5000 in your browser
2. Enter a comment in the text area
3. Click "Analyze Comment" to check for toxicity
4. View the analysis results:
   - **Status**: Approved or Flagged for Review
   - **Toxicity Level**: Safe / Moderate / High
   - **Confidence Score**: Probability of toxicity (0-100%)

### Batch Processing

1. Enter multiple comments (one per line) in the batch filter section
2. Click "Filter All" to analyze all comments
3. View statistics and individual results

### Admin Moderation Panel

1. Go to http://localhost:5000/admin
2. Login with default credentials:
   - Username: `admin`
   - Password: `admin123`
3. View pending comments for review
4. Take moderation actions: Approve, Reject, or Flag
5. Monitor analytics dashboard
6. Optionally train the model with new data

## 🔌 API Endpoints

### Comment Filtering

**GET** `/api/health` - Health check
- Returns API status

**POST** `/api/comments/filter` - Filter single comment
```json
Request:
{
  "text": "comment text",
  "user_id": "optional_user_id",
  "post_id": "optional_post_id"
}

Response:
{
  "id": 1,
  "is_toxic": false,
  "confidence": 0.123,
  "toxicity_level": "safe",
  "status": "approved",
  "message": "Comment appears appropriate"
}
```

**POST** `/api/comments/batch-filter` - Filter multiple comments
```json
Request:
{
  "comments": ["comment 1", "comment 2", ...]
}

Response:
{
  "total": 3,
  "toxic": 1,
  "safe": 2,
  "results": [...]
}
```

**GET** `/api/comments/history` - Get comment history
- Query params: `page`, `per_page`, `status`

**GET** `/api/comments/stats` - Get filtering statistics

### Admin Endpoints

**POST** `/api/admin/login` - Admin authentication

**POST** `/api/admin/moderate/<comment_id>` - Moderate a comment
```json
Request:
{
  "action": "approve|reject|flag",
  "reason": "optional reason"
}
```

**GET** `/api/admin/pending-review` - Get pending comments

**GET** `/api/admin/analytics` - Get dashboard analytics

**POST** `/api/admin/train-model` - Train the ML model
```json
Request:
{
  "training_data": [
    {"text": "comment", "label": 1},
    ...
  ]
}
```

## 🧠 Machine Learning Model

### Model Architecture
- **Vectorizer**: TF-IDF (Term Frequency-Inverse Document Frequency)
- **Classifier**: Random Forest (100 trees)
- **Feature Extraction**: Up to 5000 n-grams (1-2 word combinations)

### How It Works
1. **Text Preprocessing**: Converts text to lowercase, removes URLs, normalizes whitespace
2. **Feature Extraction**: Converts text to numerical features using TF-IDF
3. **Classification**: Random Forest predicts toxicity probability
4. **Enhancement**: Boosts score if toxic keywords detected
5. **Confidence Calculation**: Combines ML score with keyword analysis

### Training the Model

Place training data in JSON format and use the admin panel:
```json
[
  {"text": "Great post!", "label": 0},
  {"text": "Hate speech...", "label": 1},
  ...
]
```

## 🔐 Security

- Basic authentication for admin endpoints
- CORS enabled for specified origins
- Environment variables for sensitive data
- Admin credentials stored in .env
- Input validation on all endpoints

## 📊 Example Responses

### Single Comment Analysis
```json
{
  "id": 1,
  "is_toxic": true,
  "confidence": 0.87,
  "toxicity_level": "high",
  "status": "pending_review",
  "message": "Comment flagged for review"
}
```

### Statistics
```json
{
  "total_comments": 100,
  "toxic_count": 15,
  "safe_count": 85,
  "toxic_percentage": 15.0,
  "by_toxicity_level": {
    "safe": 85,
    "moderate": 10,
    "high": 5
  }
}
```

## 🛠️ Configuration

Edit `.env` to configure:
- `DEBUG`: Enable debug mode
- `ADMIN_USERNAME`: Admin login username
- `ADMIN_PASSWORD`: Admin login password
- `TOXIC_THRESHOLD`: Confidence threshold for flagging (0-1)
- `CORS_ORIGINS`: Allowed CORS origins

## 📈 Future Enhancements

- [ ] Database integration (SQLAlchemy)
- [ ] Advanced NLP models (BERT, GPT)
- [ ] Multi-language support
- [ ] Real-time WebSocket updates
- [ ] User authentication system
- [ ] Comment recommendation engine
- [ ] Export analytics reports
- [ ] Webhook integrations
- [ ] Rate limiting
- [ ] Docker containerization

## 🐛 Troubleshooting

### Port already in use
```bash
# Change port in backend/app.py or use:
python app.py --port 5001
```

### CORS errors
- Ensure frontend and backend are on same origin
- Update `CORS_ORIGINS` in .env

### Model not predicting
- Ensure model file exists or train a new model
- Check permissions on model storage directory

## 📝 License

This project is open source and available under the MIT License.

## 👥 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

For issues and questions, please open an issue in the repository.

---

**Last Updated**: 2024
**Version**: 1.0.0
