"""ML Pipeline utilities for preprocessing and analysis"""

import re
from typing import Dict, List, Tuple

class TextPreprocessor:
    """Preprocess text for ML model"""
    
    @staticmethod
    def clean_text(text: str) -> str:
        """Clean and normalize text"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    @staticmethod
    def extract_features(text: str) -> Dict:
        """Extract features from text"""
        return {
            'length': len(text),
            'word_count': len(text.split()),
            'uppercase_ratio': sum(1 for c in text if c.isupper()) / max(len(text), 1),
            'digit_ratio': sum(1 for c in text if c.isdigit()) / max(len(text), 1),
            'special_chars': sum(1 for c in text if not c.isalnum() and not c.isspace()),
        }


class CommentAnalyzer:
    """Analyze comments for toxic content"""
    
    TOXIC_KEYWORDS = {
        'hate', 'racist', 'sexist', 'abuse', 'toxic', 'offensive',
        'discriminate', 'harassment', 'threat', 'bully'
    }
    
    @staticmethod
    def has_toxic_keywords(text: str) -> bool:
        """Check if text contains toxic keywords"""
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in CommentAnalyzer.TOXIC_KEYWORDS)
    
    @staticmethod
    def get_confidence_score(ml_score: float, has_keywords: bool) -> float:
        """Calculate final confidence score"""
        base_score = ml_score
        
        # Boost score if toxic keywords found
        if has_keywords:
            base_score = min(base_score + 0.2, 1.0)
        
        return base_score
    
    @staticmethod
    def get_toxicity_level(score: float) -> str:
        """Classify toxicity level"""
        if score < 0.3:
            return 'safe'
        elif score < 0.6:
            return 'moderate'
        else:
            return 'high'


def analyze_comment(text: str, ml_score: float) -> Dict:
    """Complete analysis of a comment"""
    preprocessor = TextPreprocessor()
    analyzer = CommentAnalyzer()
    
    cleaned_text = preprocessor.clean_text(text)
    features = preprocessor.extract_features(cleaned_text)
    has_keywords = analyzer.has_toxic_keywords(cleaned_text)
    confidence = analyzer.get_confidence_score(ml_score, has_keywords)
    toxicity_level = analyzer.get_toxicity_level(confidence)
    
    return {
        'original_text': text,
        'cleaned_text': cleaned_text,
        'features': features,
        'ml_score': ml_score,
        'has_toxic_keywords': has_keywords,
        'confidence': confidence,
        'toxicity_level': toxicity_level,
        'is_toxic': confidence >= 0.5
    }
