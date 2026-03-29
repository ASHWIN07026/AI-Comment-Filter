import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import joblib
import os

class ToxicCommentDetector:
    """ML model for detecting toxic comments"""
    
    def __init__(self, model_path=None):
        self.model_path = model_path or 'toxic_model.pkl'
        self.model = None
        self.vectorizer = None
        self.is_trained = False
        
        # Try to load existing model
        if os.path.exists(self.model_path):
            self.load_model()
        else:
            self._initialize_model()
    
    def _initialize_model(self):
        """Initialize untrained model"""
        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=5000, ngram_range=(1, 2))),
            ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
        ])
    
    def train(self, texts, labels):
        """Train the model on toxic comment dataset"""
        self._initialize_model()
        self.model.fit(texts, labels)
        self.is_trained = True
        self.save_model()
        return self
    
    def predict(self, text):
        """
        Predict if a comment is toxic
        Returns probability of toxicity
        """
        if not self.is_trained:
            return 0.5  # Default middle value if not trained
        
        try:
            prob = self.model.predict_proba([text])[0][1]
            return float(prob)
        except Exception as e:
            print(f"Prediction error: {e}")
            return 0.5
    
    def predict_batch(self, texts):
        """Predict for multiple texts"""
        results = [self.predict(text) for text in texts]
        return results
    
    def save_model(self):
        """Save model to disk"""
        joblib.dump(self.model, self.model_path)
    
    def load_model(self):
        """Load model from disk"""
        try:
            self.model = joblib.load(self.model_path)
            self.is_trained = True
        except Exception as e:
            print(f"Error loading model: {e}")
            self._initialize_model()

# Initialize global detector instance
detector = ToxicCommentDetector()
