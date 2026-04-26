"""
Smart Resume Score Analyzer - Flask Application
Main application file for resume analysis web service with enhanced error handling
"""
import os
import logging
import re
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
from utils.analyzer import ResumeAnalyzer
import PyPDF2

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Security headers
@app.after_request
def set_security_headers(response):
    """Add security headers to response."""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf'}

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize analyzer
analyzer = ResumeAnalyzer()
logger.info("ResumeAnalyzer initialized successfully")


def sanitize_input(text: str) -> str:
    """Sanitize user input by removing potentially harmful content."""
    if not isinstance(text, str):
        return ""
    # Remove control characters
    text = ''.join(char for char in text if ord(char) >= 32 or char in '\n\r\t')
    # Limit length
    text = text[:10000]  # Max 10k characters
    return text


def allowed_file(filename):
    """Check if file has allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_text_from_pdf(filepath):
    """Extract text from PDF file."""
    try:
        text = []
        with open(filepath, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text.append(page.extract_text())
        return '\n'.join(text)
    except Exception as e:
        return None


def extract_text_from_txt(filepath):
    """Extract text from TXT file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        return None


@app.route('/')
def index():
    """Render main page."""
    return render_template('index.html')


@app.route('/api/analyze', methods=['POST'])
def analyze():
    """
    API endpoint to analyze resume.
    
    Accepts:
    - resume_text: Text content of resume (form field)
    - resume_file: File upload (optional, overrides text)
    
    Returns:
    JSON with analysis results or error message
    """
    try:
        resume_text = request.form.get('resume_text', '').strip()
        resume_text = sanitize_input(resume_text)
        
        # Validate text input
        if not resume_text:
            if 'resume_file' not in request.files:
                logger.warning("No resume text or file provided")
                return jsonify({
                    'error': 'Please provide resume text or upload a file.'
                }), 400
        
        # Check if file was uploaded
        if 'resume_file' in request.files:
            file = request.files['resume_file']
            if file and file.filename and allowed_file(file.filename):
                try:
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                    file.save(filepath)
                    logger.info(f"File uploaded: {filename}")
                    
                    # Extract text based on file type
                    if filename.endswith('.pdf'):
                        extracted_text = extract_text_from_pdf(filepath)
                    else:
                        extracted_text = extract_text_from_txt(filepath)
                    
                    # Clean up uploaded file
                    try:
                        os.remove(filepath)
                    except Exception as e:
                        logger.warning(f"Could not delete temp file: {e}")
                    
                    if extracted_text:
                        resume_text = extracted_text
                        logger.info("Text extracted from file successfully")
                    else:
                        logger.error("Failed to extract text from file")
                        return jsonify({
                            'error': 'Failed to extract text from file. Please try another file or paste text directly.'
                        }), 400
                except Exception as e:
                    logger.error(f"File upload error: {str(e)}")
                    return jsonify({
                        'error': f'File upload error: {str(e)}'
                    }), 400
        
        # Validate resume text length
        if not resume_text or len(resume_text.strip()) < 20:
            logger.warning("Resume text too short")
            return jsonify({
                'error': 'Please provide resume text with at least 20 characters.'
            }), 400
        
        logger.info(f"Analyzing resume ({len(resume_text)} chars)")
        
        # Perform analysis
        results = analyzer.analyze(resume_text)
        logger.info(f"Analysis complete - Score: {results['score']}")
        
        return jsonify(results), 200
    
    except RequestEntityTooLarge:
        logger.error("File too large")
        return jsonify({
            'error': 'File is too large. Maximum size is 16MB.'
        }), 413
    except Exception as e:
        logger.error(f"Analysis error: {str(e)}")
        return jsonify({
            'error': f'An error occurred during analysis: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    logger.debug("Health check requested")
    return jsonify({'status': 'ok', 'message': 'Smart Resume Score Analyzer is running'}), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    logger.warning(f"404 error: {request.path}")
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error(f"500 error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Run development server
    logger.info("Starting Smart Resume Score Analyzer...")
    app.run(
        debug=True,
        host='127.0.0.1',
        port=5000,
        use_reloader=True
    )
