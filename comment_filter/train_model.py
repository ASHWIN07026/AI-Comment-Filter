"""
Training script to initialize the ML model with sample data
Run this script before starting the Flask app for better accuracy
"""

import sys
import os
import pandas as pd

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from models.toxic_detector import detector

def train_model_from_csv(csv_path):
    """Train the model from CSV file"""
    try:
        # Load data
        df = pd.read_csv(csv_path)
        
        if 'text' not in df.columns or 'label' not in df.columns:
            print("Error: CSV must have 'text' and 'label' columns")
            return False
        
        texts = df['text'].tolist()
        labels = df['label'].tolist()
        
        print(f"Training model with {len(texts)} samples...")
        print(f"Toxic samples: {sum(labels)}")
        print(f"Safe samples: {len(labels) - sum(labels)}")
        
        # Train
        detector.train(texts, labels)
        
        print("✓ Model trained successfully!")
        print(f"✓ Model saved to: toxic_model.pkl")
        
        return True
    
    except Exception as e:
        print(f"Error training model: {e}")
        return False

def test_model():
    """Test the trained model"""
    test_comments = [
        "I love this great content",
        "This is wonderful and amazing",
        "I hate this disgusting stuff",
        "This is very offensive and toxic"
    ]
    
    print("\n--- Testing Model ---")
    for comment in test_comments:
        score = detector.predict(comment)
        is_toxic = score >= 0.5
        print(f"'{comment}' -> {score:.2%} {'(TOXIC)' if is_toxic else '(SAFE)'}")

if __name__ == '__main__':
    import os
    
    # Train from sample data
    csv_path = os.path.join(os.path.dirname(__file__), 'data', 'toxic_comments.csv')
    
    print("=== Comment Filter Model Training ===\n")
    
    if os.path.exists(csv_path):
        if train_model_from_csv(csv_path):
            test_model()
    else:
        print(f"Warning: CSV file not found at {csv_path}")
        print("Using default model (will have lower accuracy)")
    
    print("\n✓ Initialization complete! You can now start the Flask app.")
