# Quick Start Guide

## 🚀 Get Up and Running in 5 Minutes

### Prerequisites
- Python 3.7 or higher installed
- Command line/Terminal access

### Steps

#### 1️⃣ Navigate to Project Folder
```powershell
cd "d:\Smart Resume Score Analyzer"
```

#### 2️⃣ Create & Activate Virtual Environment
```powershell
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
```

#### 3️⃣ Install Dependencies
```powershell
pip install -r requirements.txt
```

You should see:
```
Successfully installed Flask-2.3.2 PyPDF2-3.0.1 python-dotenv-1.0.0 ...
```

#### 4️⃣ Run the Application
```powershell
python app.py
```

Expected output:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

#### 5️⃣ Open in Browser
Click the link or go to: **http://127.0.0.1:5000**

---

## 📝 Test the App

### Option A: Paste Sample Resume
1. Copy the content from `sample_resume.txt`
2. Paste into the textarea
3. Click "🚀 Analyze Resume"

### Option B: Upload a File
1. Click "Upload File"
2. Select a PDF or TXT file
3. Click "🚀 Analyze Resume"

### Expected Results
You should see:
- ✅ Score (0-100)
- ✅ Section checklist
- ✅ Keywords found & missing
- ✅ Smart suggestions

---

## 🛑 Stop the Server

Press `Ctrl + C` in the terminal

---

## ✅ Verification Checklist

- [ ] All files created in project folder
- [ ] Virtual environment activated
- [ ] Dependencies installed (no errors)
- [ ] Server running on localhost:5000
- [ ] Browser shows the application
- [ ] Can paste resume text
- [ ] Can click "Analyze Resume"
- [ ] Results display correctly

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run: `pip install -r requirements.txt` |
| `Port 5000 already in use` | Edit `app.py` line change `port=5000` to `port=5001` |
| Virtual environment not activating | Try: `python -m venv venv` again |
| Browser won't connect | Check if server is running and visit `http://127.0.0.1:5000` |

---

## 📚 Next Steps

1. Read [README.md](README.md) for detailed documentation
2. Customize keywords in `utils/analyzer.py`
3. Modify styling in `static/style.css`
4. Add more sections in `templates/index.html`

---

**That's it! You're ready to analyze resumes! 🎉**
