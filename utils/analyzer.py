"""
Resume Analyzer - Core analysis logic for resume scoring and insights

This module provides comprehensive resume analysis including:
- Section detection (Education, Skills, Projects, Experience)
- Keyword extraction and matching
- Resume scoring (0-100 scale)
- Smart suggestion generation based on missing elements
"""
import re
from collections import Counter
from typing import Dict, List, Tuple, Set
import logging

# Configure logging
logger = logging.getLogger(__name__)


class ResumeAnalyzer:
    """Analyzes resumes and provides scoring, sections detection, and suggestions."""
    
    def __init__(self):
        """Initialize analyzer with predefined keywords and patterns."""
        
        # Section keywords for detection (improved patterns)
        self.section_keywords = {
            'Education': [
                'education', 'academic', 'degree', 'university', 'college',
                'school', 'bachelor', 'master', 'phd', 'certification',
                'coursework', 'gpa', 'institute', 'b.tech', 'b.s', 'm.s',
                'diploma', 'bootcamp', 'graduated'
            ],
            'Skills': [
                'skills', 'technical skills', 'competencies', 'proficiencies',
                'expertise', 'abilities', 'languages', 'tools', 'programming',
                'core skills', 'key skills', 'technical proficiencies'
            ],
            'Projects': [
                'projects', 'portfolio', 'work samples', 'side projects',
                'personal projects', 'notable projects', 'implementations',
                'github', 'portfolio projects', 'featured projects'
            ],
            'Experience': [
                'experience', 'work experience', 'professional experience',
                'employment', 'internship', 'positions', 'roles', 'history',
                'professional history', 'career', 'job', 'worked'
            ]
        }
        
        # Important technical keywords to look for
        self.important_keywords = {
            'Python': ['python', 'py', 'django', 'flask', 'fastapi', 'pandas', 'numpy'],
            'Machine Learning': ['machine learning', 'ml', 'deep learning', 'neural network', 'nlp', 'computer vision', 'tensorflow', 'keras', 'pytorch'],
            'Data Analysis': ['data analysis', 'analytics', 'tableau', 'power bi', 'data visualization', 'statistical', 'statistics', 'excel'],
            'SQL': ['sql', 'database', 'mysql', 'postgresql', 'oracle', 'nosql', 'mongodb', 't-sql'],
            'Communication': ['communication', 'leadership', 'presentation', 'collaboration', 'team', 'interpersonal'],
            'JavaScript': ['javascript', 'js', 'react', 'nodejs', 'angular', 'vue', 'typescript', 'nodejs'],
            'Cloud': ['aws', 'azure', 'gcp', 'cloud', 'docker', 'kubernetes', 'heroku', 'firebase'],
            'Version Control': ['git', 'github', 'gitlab', 'bitbucket', 'svn', 'version control'],
            'API': ['api', 'rest', 'restful', 'graphql', 'json', 'xml', 'endpoint'],
            'DevOps': ['devops', 'ci/cd', 'jenkins', 'deployment', 'infrastructure', 'automation'],
            'Mobile': ['ios', 'android', 'mobile', 'react native', 'swift', 'kotlin'],
            'Web': ['html', 'css', 'web', 'frontend', 'backend', 'fullstack', 'responsive']
        }
        
        # Suggestion templates
        self.suggestion_templates = {
            'Education': "Add your educational background (degree, institution, graduation date) to establish credibility.",
            'Skills': "Enhance your resume by listing key technical and soft skills that match the job description.",
            'Projects': "Include 2-3 notable projects with descriptions of your role and impact to showcase practical experience.",
            'Experience': "Expand your professional experience section with quantifiable achievements and metrics.",
            'Keywords': "Incorporate industry-specific keywords to improve visibility and relevance to job applications.",
            'Length': "Consider expanding your resume to include more details about your accomplishments and responsibilities.",
            'Weak': "Your resume may lack some important industry keywords. Review job postings in your field and add relevant terms.",
            'Format': "Ensure consistent formatting and use clear section headers to improve readability and ATS compatibility."
        }
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize resume text."""
        # Remove extra whitespace
        text = ' '.join(text.split())
        # Convert to lowercase for analysis
        text_lower = text.lower()
        return text, text_lower
    
    def detect_sections(self, text_lower: str) -> Dict[str, bool]:
        """Detect presence of resume sections."""
        sections = {}
        
        for section_name, keywords in self.section_keywords.items():
            section_found = False
            for keyword in keywords:
                # Look for section headers (word boundaries)
                if re.search(r'\b' + re.escape(keyword) + r'\b', text_lower):
                    section_found = True
                    break
            sections[section_name] = section_found
        
        return sections
    
    def extract_keywords(self, text_lower: str) -> Tuple[List[str], List[str]]:
        """Extract found and missing keywords."""
        found_keywords = []
        
        for category, keywords in self.important_keywords.items():
            for keyword in keywords:
                if re.search(r'\b' + re.escape(keyword) + r'\b', text_lower):
                    found_keywords.append(category)
                    break
        
        # Get unique found keywords
        found_keywords = list(set(found_keywords))
        
        # Find missing keywords
        all_categories = set(self.important_keywords.keys())
        missing_keywords = list(all_categories - set(found_keywords))
        
        return sorted(found_keywords), sorted(missing_keywords)
    
    def count_skills(self, text_lower: str) -> int:
        """Estimate number of skills mentioned."""
        # Look for common skill separators and patterns
        skill_indicators = [',', '•', '-', '|']
        
        # Find skills section
        skills_section = ''
        skills_match = re.search(r'\bskills?\b.*?(?=\b(?:' + '|'.join(self.section_keywords['Experience']) + r')\b|$)', 
                                text_lower, re.IGNORECASE | re.DOTALL)
        
        if skills_match:
            skills_section = skills_match.group(0)
        
        # Count potential skills
        skill_count = 0
        for indicator in skill_indicators:
            skill_count += skills_section.count(indicator)
        
        # If no separator found, estimate from words
        if skill_count == 0:
            words = skills_section.split()
            skill_count = max(len(words) // 2, 0)
        
        return min(skill_count, 30)  # Cap at reasonable number
    
    def count_projects(self, text_lower: str) -> int:
        """Estimate number of projects mentioned."""
        # Look for project indicators
        project_indicators = ['project:', 'developed', 'created', 'built', 'github']
        project_count = 0
        
        for indicator in project_indicators:
            project_count += len(re.findall(r'\b' + re.escape(indicator) + r'\b', text_lower))
        
        return min(max(project_count // 2, 0), 10)  # Cap at reasonable number
    
    def calculate_score(self, text: str, text_lower: str, sections: Dict[str, bool],
                       found_keywords: List[str], skill_count: int, project_count: int) -> int:
        """Calculate overall resume score out of 100 with improved normalization."""
        score = 0
        
        # Section presence scoring (max 20 points) - improved
        sections_present = sum(1 for present in sections.values() if present)
        section_score = (sections_present / 4) * 20  # Normalize to 4 sections
        score += min(section_score, 20)
        
        # Skills scoring (max 20 points) - improved
        skills_score = (skill_count / 12) * 20  # Normalize to 12 skills = 20 points
        score += min(skills_score, 20)
        
        # Projects scoring (max 15 points) - improved
        projects_score = (project_count / 4) * 15  # Normalize to 4 projects = 15 points
        score += min(projects_score, 15)
        
        # Keywords scoring (max 25 points) - improved
        keywords_score = (len(found_keywords) / 8) * 25  # Normalize to 8 keywords = 25 points
        score += min(keywords_score, 25)
        
        # Length optimization (max 20 points) - improved
        word_count = len(text.split())
        if 250 <= word_count <= 700:
            score += 20
        elif 150 <= word_count <= 900:
            score += 15
        elif word_count >= 100:
            score += 10
        elif word_count >= 50:
            score += 5
        
        logger.debug(f"Score breakdown - Sections: {section_score:.1f}, Skills: {skills_score:.1f}, "
                    f"Projects: {projects_score:.1f}, Keywords: {keywords_score:.1f}")
        
        return int(min(max(score, 0), 100))
    
    def generate_suggestions(self, sections: Dict[str, bool], found_keywords: List[str],
                           skill_count: int, project_count: int, word_count: int) -> List[str]:
        """Generate actionable improvement suggestions with priority ranking."""
        suggestions = []
        
        # Priority scoring for suggestions
        priority_list = []
        
        # Check missing sections (High priority)
        for section, present in sections.items():
            if not present:
                priority_list.append((3, f"✓ Add {section}: {self.suggestion_templates[section]}"))
        
        # Check keyword strength (High priority)
        if len(found_keywords) < 6:
            priority_list.append((3, f"✓ Keyword Enhancement: {self.suggestion_templates['Keywords']}"))
        
        # Check skill count (Medium priority)
        if skill_count < 5:
            priority_list.append((2, f"✓ Skills Section: Consider adding more technical skills and tools you've used."))
        
        # Check projects (Medium priority)
        if project_count == 0:
            priority_list.append((2, f"✓ Add Projects: {self.suggestion_templates['Projects']}"))
        
        # Check length (Medium priority)
        if word_count < 200:
            priority_list.append((2, f"✓ Expand Content: {self.suggestion_templates['Length']}"))
        
        # Format and structure (Low priority)
        if len(suggestions) < 2:
            priority_list.append((1, f"✓ Format & ATS Optimization: {self.suggestion_templates['Format']}"))
        
        # Sort by priority (high to low) and extract suggestions
        priority_list.sort(key=lambda x: x[0], reverse=True)
        suggestions = [sug for _, sug in priority_list[:5]]
        
        logger.debug(f"Generated {len(suggestions)} suggestions")
        return suggestions
    
    def analyze(self, resume_text: str) -> Dict:
        """
        Perform complete resume analysis.
        
        Args:
            resume_text: Raw resume text to analyze
            
        Returns:
            Dictionary containing:
            - score: Overall score (0-100)
            - sections: Dict of detected sections
            - keywords_found: List of found keywords
            - keywords_missing: List of missing keywords
            - suggestions: List of improvement suggestions
            - metrics: Additional metrics
        """
        # Clean text
        text, text_lower = self.clean_text(resume_text)
        
        # Detect sections
        sections = self.detect_sections(text_lower)
        
        # Extract keywords
        found_keywords, missing_keywords = self.extract_keywords(text_lower)
        
        # Count skills and projects
        skill_count = self.count_skills(text_lower)
        project_count = self.count_projects(text_lower)
        word_count = len(text.split())
        
        # Calculate score
        score = self.calculate_score(text, text_lower, sections, found_keywords, skill_count, project_count)
        
        # Generate suggestions
        suggestions = self.generate_suggestions(sections, found_keywords, skill_count, project_count, word_count)
        
        return {
            'score': score,
            'sections': sections,
            'keywords_found': found_keywords,
            'keywords_missing': missing_keywords,
            'suggestions': suggestions,
            'metrics': {
                'word_count': word_count,
                'skill_count': skill_count,
                'project_count': project_count,
                'keyword_count': len(found_keywords)
            }
        }
