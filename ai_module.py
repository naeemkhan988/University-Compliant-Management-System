from textblob import TextBlob
from spellchecker import SpellChecker
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import os

# Try to import spacy, but don't fail if unavailable
try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False

nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

# Lazy load spacy model
nlp = None

def load_nlp_model():
    """Load spacy model lazily"""
    global nlp
    if nlp is not None:
        return nlp
    
    if not SPACY_AVAILABLE:
        return None
    
    try:
        nlp = spacy.load('en_core_web_sm')
    except OSError:
        print("⚠️  Spacy model 'en_core_web_sm' not found. NLP features will be limited.")
        return None
    return nlp

# Lazy loading variables
model = None
vectorizer = None

def load_model():
    """Load or train the model on first use"""
    global model, vectorizer
    
    if model is not None and vectorizer is not None:
        return model, vectorizer
    
    # Train model if not exists (run once)
    if not os.path.exists('classifier.joblib'):
        try:
            # Sample training - replace with your CSV
            from pandas import read_csv
            df = read_csv('training_data.csv')
            vectorizer = TfidfVectorizer()
            X = vectorizer.fit_transform(df['text'])
            model = LogisticRegression()
            model.fit(X, df['department'])
            joblib.dump((model, vectorizer), 'classifier.joblib')
        except Exception as e:
            print(f"Error training model: {e}. Using default classifier.")
            # Create a dummy model as fallback
            vectorizer = TfidfVectorizer()
            model = LogisticRegression()
    else:
        try:
            model, vectorizer = joblib.load('classifier.joblib')
        except Exception as e:
            print(f"Error loading classifier.joblib: {e}. Training new model...")
            # Try to train new model
            try:
                from pandas import read_csv
                df = read_csv('training_data.csv')
                vectorizer = TfidfVectorizer()
                X = vectorizer.fit_transform(df['text'])
                model = LogisticRegression()
                model.fit(X, df['department'])
                joblib.dump((model, vectorizer), 'classifier.joblib')
            except Exception as train_e:
                print(f"Error training new model: {train_e}. Using minimal fallback.")
                vectorizer = TfidfVectorizer()
                model = LogisticRegression()
    
    return model, vectorizer

spell = SpellChecker()
stop_words = set(stopwords.words('english'))
departments = ['Academic', 'Maintenance', 'Hostel', 'IT', 'Admin']  # From proposal

def correct_spelling(text):
    corrected = ' '.join(spell.correction(word) if spell.correction(word) else word for word in text.split())
    return TextBlob(corrected).correct().string  # Double correction for better accuracy

def normalize_text(text):
    text = re.sub(r'[^\w\s]', '', text.lower())  # Remove emojis/punct
    text = re.sub(r'\s+', ' ', text)  # Extra spaces
    tokens = nltk.word_tokenize(text)
    filtered = [word for word in tokens if word not in stop_words]
    return ' '.join(filtered)

def understand_text(text):
    """Extract keywords from text using spacy if available, else fallback to simple tokenization"""
    nlp_model = load_nlp_model()
    
    if nlp_model is not None:
        try:
            doc = nlp_model(text)
            keywords = [token.text for token in doc if token.pos_ in ['NOUN', 'VERB']]
            return keywords
        except:
            pass
    
    # Fallback: simple keyword extraction from normalized text
    tokens = nltk.word_tokenize(text.lower())
    keywords = [token for token in tokens if len(token) > 3 and token not in stop_words and re.match(r'^[a-z]+$', token)]
    return list(set(keywords))[:10]  # Return top 10 unique keywords

def classify_department(text):
    model_obj, vectorizer_obj = load_model()
    normalized = normalize_text(correct_spelling(text))
    try:
        X = vectorizer_obj.transform([normalized])
        pred = model_obj.predict(X)[0]
        return pred if pred in departments else 'Admin'  # Fallback
    except:
        return 'Admin'  # Fallback on error

def process_complaint(text):
    corrected = correct_spelling(text)
    normalized = normalize_text(corrected)
    keywords = understand_text(normalized)
    department = classify_department(normalized)
    return corrected, normalized, keywords, department