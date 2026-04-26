"""
API Documentation and Swagger configuration
"""

API_DOCS = {
    "openapi": "3.0.0",
    "info": {
        "title": "Smart Resume Score Analyzer API",
        "description": "API for analyzing resumes and providing scoring, section detection, keyword analysis, and suggestions",
        "version": "1.0.0",
        "contact": {
            "name": "Support",
            "url": "https://github.com/mandeep6207/Ats-Resume-Checker-Lite"
        }
    },
    "servers": [
        {
            "url": "http://127.0.0.1:5000",
            "description": "Development server"
        }
    ],
    "paths": {
        "/api/analyze": {
            "post": {
                "summary": "Analyze a resume",
                "description": "Analyze resume content and return score, sections, keywords, and suggestions",
                "requestBody": {
                    "required": True,
                    "content": {
                        "multipart/form-data": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "resume_text": {"type": "string", "description": "Resume text content"},
                                    "resume_file": {"type": "string", "format": "binary", "description": "PDF or TXT file"}
                                }
                            }
                        }
                    }
                },
                "responses": {
                    "200": {
                        "description": "Successful analysis",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "score": {"type": "integer"},
                                        "sections": {"type": "object"},
                                        "keywords_found": {"type": "array"},
                                        "keywords_missing": {"type": "array"},
                                        "suggestions": {"type": "array"},
                                        "metrics": {"type": "object"}
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "/api/health": {
            "get": {
                "summary": "Health check",
                "responses": {
                    "200": {"description": "Service is running"}
                }
            }
        }
    }
}
