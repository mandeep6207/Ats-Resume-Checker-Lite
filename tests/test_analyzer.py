"""Unit tests for resume analyzer"""
import unittest
from utils.analyzer import ResumeAnalyzer


class TestResumeAnalyzer(unittest.TestCase):
    """Test cases for ResumeAnalyzer class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.analyzer = ResumeAnalyzer()
    
    def test_analyzer_initialization(self):
        """Test that analyzer initializes correctly"""
        self.assertIsNotNone(self.analyzer)
        self.assertIsNotNone(self.analyzer.section_keywords)
        self.assertIsNotNone(self.analyzer.important_keywords)
    
    def test_clean_text(self):
        """Test text cleaning functionality"""
        text = "  Test   Resume  "
        cleaned, lower = self.analyzer.clean_text(text)
        self.assertEqual(cleaned, "Test Resume")
        self.assertEqual(lower, "test resume")
    
    def test_section_detection(self):
        """Test section detection"""
        resume = "Education: BS in Computer Science. Skills: Python, SQL"
        sections = self.analyzer.detect_sections(resume.lower())
        self.assertTrue(sections.get('Education'))
        self.assertTrue(sections.get('Skills'))
    
    def test_keyword_extraction(self):
        """Test keyword extraction"""
        resume = "Python developer with SQL and AWS experience"
        found, missing = self.analyzer.extract_keywords(resume.lower())
        self.assertIn('Python', found)
        self.assertIn('SQL', found)
        self.assertIn('Cloud', found)
    
    def test_score_range(self):
        """Test that score is always between 0-100"""
        resume = "Test resume content"
        result = self.analyzer.analyze(resume)
        self.assertGreaterEqual(result['score'], 0)
        self.assertLessEqual(result['score'], 100)
    
    def test_analyze_output_structure(self):
        """Test that analyze returns expected structure"""
        resume = "Test resume with education and skills"
        result = self.analyzer.analyze(resume)
        self.assertIn('score', result)
        self.assertIn('sections', result)
        self.assertIn('keywords_found', result)
        self.assertIn('keywords_missing', result)
        self.assertIn('suggestions', result)
        self.assertIn('metrics', result)


if __name__ == '__main__':
    unittest.main()
