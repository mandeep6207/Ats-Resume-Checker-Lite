"""
Smart Resume Score Analyzer - Flask Application
Main application file for resume analysis web service
"""
import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from utils.analyzer import ResumeAnalyzer
import PyPDF2

app = Flask(__name__)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf'}

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize analyzer
analyzer = ResumeAnalyzer()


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
    JSON with analysis results
    """
    try:
        resume_text = request.form.get('resume_text', '').strip()
        
        # Check if file was uploaded
        if 'resume_file' in request.files:
            file = request.files['resume_file']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                # Extract text based on file type
                if filename.endswith('.pdf'):
                    extracted_text = extract_text_from_pdf(filepath)
                else:
                    extracted_text = extract_text_from_txt(filepath)
                
                # Clean up uploaded file
                try:
                    os.remove(filepath)
                except:
                    pass
                
                if extracted_text:
                    resume_text = extracted_text
                else:
                    return jsonify({
                        'error': 'Failed to extract text from file. Please try another file or paste text directly.'
                    }), 400
        
        # Validate that we have resume text
        if not resume_text or len(resume_text.strip()) < 20:
            return jsonify({
                'error': 'Please provide resume text with at least 20 characters.'
            }), 400
        
        # Perform analysis
        results = analyzer.analyze(resume_text)
        
        return jsonify(results), 200
    
    except Exception as e:
        return jsonify({
            'error': f'An error occurred during analysis: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'ok', 'message': 'Smart Resume Score Analyzer is running'}), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Run development server
    app.run(
        debug=True,
        host='127.0.0.1',
        port=5000,
        use_reloader=True
    )
