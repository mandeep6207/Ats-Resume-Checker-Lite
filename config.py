"""
Configuration file for Smart Resume Score Analyzer
Customize settings here without modifying main app files
"""

# ============================================
# Flask Configuration
# ============================================

FLASK_CONFIG = {
    'DEBUG': True,
    'HOST': '127.0.0.1',
    'PORT': 5000,
    'MAX_CONTENT_LENGTH': 16 * 1024 * 1024,  # 16MB
    'ALLOWED_EXTENSIONS': {'txt', 'pdf'}
}

# ============================================
# Analysis Configuration
# ============================================

# Resume length optimal range (in words)
OPTIMAL_WORD_RANGE = {
    'min': 200,
    'max': 600,
    'target': 400
}

# Scoring weights (should sum to 100)
SCORING_WEIGHTS = {
    'sections': 20,      # Max points for sections
    'skills': 20,        # Max points for skills count
    'projects': 15,      # Max points for projects
    'keywords': 25,      # Max points for keywords
    'length': 20         # Max points for length optimization
}

# ============================================
# Keywords Configuration
# ============================================

# Important keywords organized by category
IMPORTANT_KEYWORDS = {
    'Python': ['python', 'py'],
    'Machine Learning': ['machine learning', 'ml', 'deep learning', 'neural network', 'nlp', 'computer vision'],
    'Data Analysis': ['data analysis', 'analytics', 'tableau', 'power bi', 'data visualization', 'statistical'],
    'SQL': ['sql', 'database', 'mysql', 'postgresql', 'oracle', 'nosql', 'mongodb'],
    'Communication': ['communication', 'leadership', 'presentation', 'collaboration', 'team'],
    'JavaScript': ['javascript', 'js', 'react', 'nodejs', 'angular', 'vue'],
    'Cloud': ['aws', 'azure', 'gcp', 'cloud', 'docker', 'kubernetes'],
    'Version Control': ['git', 'github', 'gitlab', 'bitbucket', 'svn'],
    'API': ['api', 'rest', 'restful', 'graphql', 'json', 'xml'],
    'DevOps': ['devops', 'ci/cd', 'jenkins', 'deployment', 'infrastructure']
}

# ============================================
# Section Keywords Configuration
# ============================================

SECTION_KEYWORDS = {
    'Education': [
        'education', 'academic', 'degree', 'university', 'college',
        'school', 'bachelor', 'master', 'phd', 'certification',
        'coursework', 'gpa'
    ],
    'Skills': [
        'skills', 'technical skills', 'competencies', 'proficiencies',
        'expertise', 'abilities', 'languages', 'tools'
    ],
    'Projects': [
        'projects', 'portfolio', 'work samples', 'side projects',
        'personal projects', 'notable projects', 'implementations'
    ],
    'Experience': [
        'experience', 'work experience', 'professional experience',
        'employment', 'internship', 'positions', 'roles'
    ]
}

# ============================================
# Suggestion Templates
# ============================================

SUGGESTION_TEMPLATES = {
    'Education': "Add your educational background (degree, institution, graduation date) to establish credibility.",
    'Skills': "Enhance your resume by listing key technical and soft skills that match the job description.",
    'Projects': "Include 2-3 notable projects with descriptions of your role and impact to showcase practical experience.",
    'Experience': "Expand your professional experience section with quantifiable achievements and metrics.",
    'Keywords': "Incorporate industry-specific keywords to improve visibility and relevance to job applications.",
    'Length': "Consider expanding your resume to include more details about your accomplishments and responsibilities.",
    'Weak': "Your resume may lack some important industry keywords. Review job postings in your field and add relevant terms.",
    'Format': "Ensure consistent formatting and use clear section headers to improve readability and ATS compatibility."
}

# ============================================
# Score Thresholds
# ============================================

SCORE_THRESHOLDS = {
    'excellent': 90,      # >= 90
    'great': 80,          # >= 80
    'good': 70,           # >= 70
    'fair': 50,           # >= 50
    'needs_improvement': 0  # < 50
}

SCORE_DESCRIPTIONS = {
    'excellent': '🌟 Excellent! Your resume is very strong.',
    'great': '👍 Great! Your resume is well-structured.',
    'good': '📈 Good! Consider the suggestions below.',
    'fair': '⚠️ Fair! Follow the suggestions to improve.',
    'needs_improvement': '📝 Needs improvement. Check the recommendations below.'
}

# ============================================
# Logging Configuration
# ============================================

LOGGING_CONFIG = {
    'level': 'INFO',  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'logs/app.log'
}

# ============================================
# UI Configuration
# ============================================

UI_CONFIG = {
    'theme_primary_color': '#0d6efd',
    'theme_success_color': '#198754',
    'max_suggestions': 5,
    'animation_speed': 'normal'  # fast, normal, slow
}

# ============================================
# Thresholds for Suggestions
# ============================================

SUGGESTION_THRESHOLDS = {
    'min_skills': 5,
    'min_projects': 1,
    'min_keywords': 5,
    'min_word_count': 150
}

# ============================================
# Feature Flags
# ============================================

FEATURES = {
    'file_upload_enabled': True,
    'pdf_support': True,
    'text_extraction_enabled': True,
    'analytics_enabled': False,  # Set to True for usage tracking
    'dark_mode_enabled': True
}

# ============================================
# Export Configuration (for future use)
# ============================================

EXPORT_CONFIG = {
    'formats': ['json', 'pdf', 'csv'],
    'include_detailed_metrics': True
}

# ============================================
# Advanced Configuration
# ============================================

# Normalize scores to favor certain metrics
SCORE_NORMALIZATION = {
    'sections_count_max': 4,      # Maximum sections to detect
    'skills_count_max': 15,       # Skills estimation ceiling
    'projects_count_max': 5,      # Projects estimation ceiling
    'keywords_count_max': 10      # Keywords categories ceiling
}

# Customize keyword matching
KEYWORD_MATCHING = {
    'case_sensitive': False,
    'word_boundary': True,  # Require word boundaries
    'fuzzy_matching': False,  # For future: enable fuzzy matching
    'minimum_match_score': 0.8
}
