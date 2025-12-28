#!/usr/bin/env python
"""
Script to train and save the AI classifier model.
Run this once before starting the application.
"""

import joblib
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from pandas import read_csv
import sys

def train_and_save_model():
    """Train the model from training_data.csv and save it"""
    try:
        # Check if training data exists
        if not os.path.exists('training_data.csv'):
            print("⚠️  training_data.csv not found!")
            print("Creating a minimal training dataset...")
            create_minimal_training_data()
        
        # Load training data
        print("📚 Loading training data...")
        df = read_csv('training_data.csv')
        
        if len(df) == 0:
            raise ValueError("Training data is empty!")
        
        print(f"✓ Loaded {len(df)} training samples")
        
        # Train vectorizer
        print("🔧 Training TF-IDF vectorizer...")
        vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
        X = vectorizer.fit_transform(df['text'])
        
        # Train classifier
        print("🤖 Training Logistic Regression model...")
        model = LogisticRegression(max_iter=1000, random_state=42)
        model.fit(X, df['department'])
        
        # Save model
        print("💾 Saving model to classifier.joblib...")
        joblib.dump((model, vectorizer), 'classifier.joblib')
        
        print("✅ Model trained and saved successfully!")
        print(f"📊 Model accuracy on training data: {model.score(X, df['department']):.2%}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error training model: {e}")
        import traceback
        traceback.print_exc()
        return False

def create_minimal_training_data():
    """Create a minimal training dataset if none exists"""
    try:
        import pandas as pd
        
        training_data = {
            'text': [
                'broken chair in classroom building',
                'water leak in dormitory',
                'computer lab not working',
                'faulty electrical wiring',
                'missing course materials',
                'enrollment issues',
                'academic transcript problem',
                'hostel room assignment',
                'internet connection failure',
                'IT system down',
                'academic dean meeting needed',
                'maintenance request',
            ],
            'department': [
                'Maintenance',
                'Maintenance',
                'IT',
                'Maintenance',
                'Academic',
                'Academic',
                'Academic',
                'Hostel',
                'IT',
                'IT',
                'Admin',
                'Maintenance',
            ]
        }
        
        df = pd.DataFrame(training_data)
        df.to_csv('training_data.csv', index=False)
        print("✓ Created minimal training_data.csv")
        
    except Exception as e:
        print(f"❌ Error creating training data: {e}")
        raise

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 AI Classifier Model Training")
    print("=" * 50)
    
    success = train_and_save_model()
    
    if success:
        print("\n✅ Model is ready! You can now run the application.")
        sys.exit(0)
    else:
        print("\n⚠️  Model training failed. Check the errors above.")
        sys.exit(1)
