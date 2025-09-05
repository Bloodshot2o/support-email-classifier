import pickle
import sys
from preprocess import clean_text

# Load model and vectorizer
with open("models/classifier.pkl", "rb") as f:
    clf = pickle.load(f)

with open("models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Predict function
def predict_category(email_text: str):
    cleaned = clean_text(email_text)
    vec = vectorizer.transform([cleaned])
    return clf.predict(vec)[0]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python src/predict.py 'Your email text here'")
    else:
        email_text = sys.argv[1]
        prediction = predict_category(email_text)
        print(f"📧 Email classified as: {prediction}")
