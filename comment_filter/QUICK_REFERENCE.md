
# 🛡️ AI Comment Filter - Quick Reference

## 🚀 Start Here (2 minutes)

### For Windows Users:
```
1. Open folder: d:\Tamizhanskills Project\comment_filter
2. Double-click: run.bat
3. Wait for "Starting Flask server..."
4. Open browser: http://localhost:5000
```

### For Mac/Linux Users:
```bash
cd "d:\Tamizhanskills Project\comment_filter"
chmod +x run.sh
./run.sh
```

---

## 📌 Key Endpoints

| Purpose | URL |
|---------|-----|
| 🎯 Comment Filter | http://localhost:5000 |
| ⚙️ Admin Panel | http://localhost:5000/admin |
| 🔧 API Health | http://localhost:5000/api/health |

---

## 👤 Admin Login

| Field | Value |
|-------|-------|
| Username | `admin` |
| Password | `admin123` |

⚠️ Change in `.env` before production

---

## 🧪 Test These

### Safe Comment
```
Text: "I love this amazing content"
Expected: ✓ SAFE (Approved)
```

### Toxic Comment
```
Text: "I hate this disgusting trash"
Expected: ⚠️ HIGH (Pending Review)
```

### Batch Test
```
Comment 1: Great job!
Comment 2: Hate it
Comment 3: Well done
Expected: 2 Safe, 1 Toxic
```

---

## 📂 Important Files

| File | Purpose |
|------|---------|
| `run.bat` | Start on Windows |
| `run.sh` | Start on Linux/Mac |
| `backend/app.py` | Flask server |
| `frontend/index.html` | User interface |
| `frontend/admin.html` | Admin panel |
| `.env` | Configuration |
| `train_model.py` | Train ML model |

---

## 🔧 Troubleshooting

### "Port 5000 already in use"
```python
# Edit backend/app.py, line 76:
app.run(debug=Config.DEBUG, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### "Module not found"
```bash
pip install -r backend/requirements.txt
```

### "CORS Error"
```
Edit .env:
CORS_ORIGINS=http://localhost:5000
```

---

## 📊 What You Have

✅ Real-time comment filtering
✅ Machine Learning model (Random Forest)
✅ Admin moderation panel
✅ Analytics dashboard
✅ Batch processing
✅ 11 API endpoints
✅ Clean responsive UI
✅ Complete documentation
✅ Ready for production

---

## 🎯 API Quick Test

### Using Browser Console:
```javascript
// Filter single comment
fetch('http://localhost:5000/api/comments/filter', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({text: 'I love this'})
}).then(r => r.json()).then(console.log)

// Get stats
fetch('http://localhost:5000/api/comments/stats')
  .then(r => r.json())
  .then(console.log)
```

---

## 📈 Features Overview

| Feature | Status | Details |
|---------|--------|---------|
| Comment Filtering | ✅ | Real-time toxic detection |
| ML Model | ✅ | Random Forest classifier |
| Admin Panel | ✅ | Moderation dashboard |
| Analytics | ✅ | 6+ metrics tracked |
| Batch Process | ✅ | Multiple comments at once |
| Training | ✅ | Retrain with new data |
| API | ✅ | 11 RESTful endpoints |
| Security | ✅ | Basic auth + CORS |

---

## 🚀 Next Steps After Starting

1. **User Testing**: Try filtering comments
2. **Admin Dashboard**: Login and review comments
3. **Batch Process**: Test multiple comments
4. **Train Model**: Improve accuracy with your data
5. **Production**: Deploy with gunicorn/uwsgi

---

## 📚 Documentation

- 📖 **README.md** - Full documentation (800+ lines)
- 📖 **SETUP_GUIDE.md** - Detailed setup instructions (300+ lines)
- 📖 **PROJECT_SUMMARY.md** - Feature checklist
- 📖 **QUICK_REFERENCE.md** - This file!

---

## 💡 Configuration Tips

Edit `.env` file to customize:
```ini
DEBUG=False                    # Disable debug mode
ADMIN_USERNAME=myname         # Change admin username
ADMIN_PASSWORD=mypass         # Change admin password
TOXIC_THRESHOLD=0.5           # Sensitivity (0-1)
CORS_ORIGINS=http://my-app    # Your domain
```

---

## 🎓 Understanding Results

### Toxicity Levels:
- 🟢 **SAFE** (0-30%) - Appropriate
- 🟡 **MODERATE** (30-60%) - Review recommended
- 🔴 **HIGH** (60-100%) - Should be removed

### Statuses:
- ✅ **Approved** - Visible to users
- ⏳ **Pending Review** - Needs admin decision
- ❌ **Rejected** - Removed from platform

---

## 🆘 Need Help?

1. Check **SETUP_GUIDE.md** for detailed troubleshooting
2. See **README.md** for API documentation
3. Verify Python 3.8+ is installed: `python --version`
4. Ensure virtual environment is activated

---

## 📞 System Requirements

- Python 3.8 or higher
- 500MB disk space
- Modern web browser
- Windows, Mac, or Linux

---

**Ready to go!** 🚀 Run `run.bat` (Windows) or `./run.sh` (Mac/Linux) to get started.
