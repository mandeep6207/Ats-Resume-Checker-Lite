# Smart Resume Score Analyzer

[![Tests](https://github.com/mandeep6207/Ats-Resume-Checker-Lite/workflows/Tests/badge.svg)](https://github.com/mandeep6207/Ats-Resume-Checker-Lite/actions)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-2.3-blue.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A lightweight, production-ready web application that analyzes resumes and provides intelligent scoring, section detection, keyword analysis, and personalized improvement suggestions.

## 🎯 Features

✅ **Resume Scoring** - Score out of 100 based on 5 key factors  
✅ **Section Detection** - Identify Education, Skills, Projects, and Experience sections  
✅ **Keyword Analysis** - Find 12+ technology keywords across categories  
✅ **Smart Suggestions** - Priority-ranked improvement recommendations  
✅ **File Upload** - Support for PDF and TXT file uploads  
✅ **Modern UI** - Responsive Bootstrap 5 interface with smooth animations  
✅ **No External APIs** - Runs completely locally with no external dependencies  
✅ **Production Ready** - Docker support, CI/CD pipelines, and comprehensive testing  
✅ **Well Tested** - Unit tests and integration tests included  
✅ **Fully Documented** - 7+ documentation files and API docs  

## 🛠️ Tech Stack

- **Backend**: Python 3.9+ with Flask 2.3
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **File Processing**: PyPDF2 for PDF extraction
- **Deployment**: Docker, Docker Compose, Heroku, AWS
- **Testing**: pytest, unittest
- **CI/CD**: GitHub Actions

## 🎯 Features

✅ **Resume Scoring** - Score out of 100 based on multiple factors
✅ **Section Detection** - Identify Education, Skills, Projects, and Experience sections
✅ **Keyword Analysis** - Find important tech keywords and suggest missing ones
✅ **Smart Suggestions** - Get personalized improvement recommendations
✅ **File Upload** - Support for PDF and TXT file uploads
✅ **Fast Analysis** - Completes in under 2 seconds
✅ **No External APIs** - Runs completely locally
✅ **Beautiful UI** - Modern, responsive Bootstrap 5 interface

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **File Processing**: PyPDF2 for PDF extraction
- **Analysis**: Custom NLP logic with keyword matching

## 📋 Requirements

- Python 3.7+
- pip (Python package manager)

## 🚀 Installation & Setup

### Step 1: Clone/Download Project

```bash
cd "d:\Smart Resume Score Analyzer"
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000/`

## 📖 Usage

1. **Paste Resume Text**: Copy your resume and paste it into the text area
2. **Or Upload File**: Click to upload a PDF or TXT file (overrides pasted text)
3. **Click Analyze**: Press the "Analyze Resume" button
4. **Review Results**:
   - See your overall score out of 100
   - Check which sections are present/missing
   - Review found and missing keywords
   - Read personalized suggestions

## 📊 Scoring System

The resume score (0-100) is calculated based on:

- **Sections Present** (20 points max): Education, Skills, Projects, Experience
- **Skills Count** (20 points max): Number of skills mentioned
- **Projects** (15 points max): Number of projects mentioned
- **Keywords** (25 points max): Important tech keywords found
- **Length** (20 points max): Optimal resume length (200-600 words)

## 🔑 Tracked Keywords

The analyzer looks for:
- Python
- Machine Learning
- Data Analysis
- SQL
- Communication
- JavaScript
- Cloud (AWS, Azure, GCP)
- Version Control (Git)
- API Development
- DevOps

## 🎨 Project Structure

```
Smart Resume Score Analyzer/
├── app.py                 # Flask application main file
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Frontend UI
├── static/
│   └── style.css         # Styling and animations
├── utils/
│   ├── __init__.py
│   └── analyzer.py       # Resume analysis logic
└── uploads/              # Temporary file uploads (auto-created)
```

## 🔧 API Endpoints

### POST /api/analyze

Analyzes a resume and returns scoring data.

**Request**:
```json
{
  "resume_text": "Your resume text here",
  "resume_file": "<optional PDF or TXT file>"
}
```

**Response**:
```json
{
  "score": 78,
  "sections": {
    "Education": true,
    "Skills": true,
    "Projects": false,
    "Experience": true
  },
  "keywords_found": ["Python", "SQL", "Communication"],
  "keywords_missing": ["Machine Learning", "Cloud"],
  "suggestions": ["Add projects section...", "Include ML experience..."],
  "metrics": {
    "word_count": 350,
    "skill_count": 8,
    "project_count": 0,
    "keyword_count": 3
  }
}
```

### GET /api/health

Health check endpoint.

## ⚙️ Configuration

Edit `app.py` to modify:

- **Port**: Change `port=5000` to desired port
- **Debug Mode**: Set `debug=False` for production
- **Max File Size**: Modify `MAX_CONTENT_LENGTH` 
- **Allowed Extensions**: Update `ALLOWED_EXTENSIONS`

## 🔍 How Analysis Works

1. **Text Normalization**: Converts text to lowercase and removes extra whitespace
2. **Section Detection**: Uses regex patterns to find section headers
3. **Keyword Extraction**: Searches for important technical keywords
4. **Metrics Calculation**: Counts skills, projects, and measures content length
5. **Score Generation**: Combines all metrics into 0-100 score
6. **Suggestion Generation**: Creates personalized recommendations based on analysis

## 💡 Tips for Best Results

- Use clear section headers (Education, Skills, Projects, Experience)
- Include relevant technical keywords and tool names
- Mention specific projects and their impact
- List skills clearly (comma-separated or bullet points)
- Aim for 200-600 words for optimal score
- Use standard resume formats and terminology

## 🐛 Troubleshooting

**Port Already in Use**:
```bash
# Use a different port
# Modify app.py: app.run(port=5001)
```

**PyPDF2 Errors**:
```bash
# Reinstall PyPDF2
pip install --upgrade PyPDF2
```

**File Upload Not Working**:
- Ensure file size is under 16MB
- Check file format (PDF or TXT only)
- Try pasting content directly instead

## 📝 Sample Resume Analysis

```
Input: "Education: BS in Computer Science from MIT. Skills: Python, SQL, Machine Learning.
Experience: Senior Software Engineer at Tech Company..."

Output:
- Score: 68/100
- Sections: ✅ Education, ✅ Skills, ❌ Projects, ✅ Experience
- Keywords Found: Python, SQL, Machine Learning
- Suggestions: Add projects section, Include more technical details
```

## 🚀 Production Deployment

For production, use a WSGI server:

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📄 License

This project is open source and available for personal and commercial use.

## 👨‍💻 Development Notes

- All analysis happens locally (no external APIs)
- No resume data is stored or transmitted
- Suitable for both beginners and professionals
- Easy to extend with additional analysis features

## 🤝 Contributing

Feel free to extend the analyzer with:
- More keyword categories
- Additional scoring metrics
- Enhanced PDF extraction
- Better section detection
- Custom suggestion templates

## 📞 Support

For issues or questions, check:
1. Ensure all dependencies are installed: `pip install -r requirements.txt`
2. Verify Python version: `python --version` (3.7+)
3. Check if port 5000 is available
4. Review error messages in terminal

---

**Made with ❤️ for job seekers** | No data collection | Completely private
