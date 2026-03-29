# Project Setup and Testing Guide

## 🚀 Getting Started

### Option 1: Automated Startup (Windows)
1. Double-click `run.bat`
2. Wait for dependencies to install and model to train
3. Open http://localhost:5000 in browser

### Option 2: Automated Startup (Linux/Mac)
1. Open terminal and navigate to project directory
2. Run `chmod +x run.sh && ./run.sh`
3. Wait for setup to complete
4. Open http://localhost:5000 in browser

### Option 3: Manual Setup

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt

# Train model (optional but recommended)
python train_model.py

# Start server
cd backend
python app.py
```

## 📝 Default Credentials

- **Username**: admin
- **Password**: admin123

⚠️ Change these in production by editing `.env` file

## 💻 Testing the System

### Test 1: Basic Comment Filtering

1. Go to http://localhost:5000
2. Enter comment: "I love this amazing content"
3. Result should show: SAFE, Confidence ~10%

### Test 2: Toxic Detection

1. Enter comment: "I hate this disgusting trash"
2. Result should show: HIGH toxicity, Confidence ~85%

### Test 3: Batch Processing

1. Enter multiple comments:
   ```
   Great job everyone
   This is terrible
   Well done
   I hate this
   ```
2. Click "Filter All"
3. System should show 2 safe and 2 toxic comments

### Test 4: Admin Panel

1. Go to http://localhost:5000/admin
2. Login with admin/admin123
3. View dashboard and pending comments
4. Approve/Reject comments

## 🔧 Troubleshooting

### Issue: "Address already in use"
**Solution**: Change port in `backend/app.py` line 76

### Issue: "ModuleNotFoundError"
**Solution**: Ensure virtual environment is activated

### Issue: "CORS errors in console"
**Solution**: Update CORS_ORIGINS in `.env` file

### Issue: Model predictions are inaccurate
**Solution**: Train model with more data using admin panel

## 📊 Example Requests

### Filter Comment (cURL)
```bash
curl -X POST http://localhost:5000/api/comments/filter \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this", "user_id": "user123"}'
```

### Batch Filter (cURL)
```bash
curl -X POST http://localhost:5000/api/comments/batch-filter \
  -H "Content-Type: application/json" \
  -d '{"comments": ["Great!", "Hate this", "Amazing"]}'
```

### Admin Login (cURL)
```bash
curl -X POST http://localhost:5000/api/admin/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

## 🎓 Understanding the Results

### Toxicity Levels
- **SAFE** (0-30%): Not toxic, appropriate for platform
- **MODERATE** (30-60%): Potentially problematic, review recommended
- **HIGH** (60-100%): Likely toxic, should be reviewed/removed

### Status States
- **Approved**: Comment passed filtering, visible to users
- **Pending Review**: Flagged for admin review
- **Rejected**: Comment removed by admin

## 📈 Performance Tips

1. **Batch Processing**: Use batch endpoint for multiple comments
2. **Caching**: Results are cached in-memory
3. **Model Training**: Regularly train with domain-specific data
4. **Database**: Consider adding PostgreSQL for production
5. **Redis**: Add caching layer for high traffic

## 🔒 Production Deployment

Before deploying to production:

1. ✅ Change admin credentials in `.env`
2. ✅ Set `DEBUG=False` in `.env`
3. ✅ Use HTTPS/TLS encryption
4. ✅ Set strong `SECRET_KEY` in `.env`
5. ✅ Add database (PostgreSQL recommended)
6. ✅ Implement rate limiting
7. ✅ Add logging and monitoring
8. ✅ Deploy with gunicorn/uwsgi
9. ✅ Use reverse proxy (nginx)
10. ✅ Enable CORS only for allowed domains

## 📞 API Rate Limits

Current implementation has no rate limits. Add the following in production:

```python
from flask_limiter import Limiter
limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/comments/filter')
@limiter.limit("100/day")
def filter_comment():
    ...
```

## 🧪 Model Retraining

To improve accuracy with your own data:

1. Prepare CSV with columns: `text`, `label` (0=safe, 1=toxic)
2. Go to Admin Panel → Model Training
3. Paste JSON formatted data
4. Click "Train Model"
5. System will retrain and save new model

Example format:
```json
[
  {"text": "Great comment!", "label": 0},
  {"text": "Hate this!", "label": 1}
]
```

---

## 📞 Support

For issues and detailed documentation, see [README.md](README.md)
