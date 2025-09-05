import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from preprocess import label_email, clean_text

# Load dataset
df = pd.read_csv("data/Sample_Support_Emails_Dataset.csv")

# Apply labeling
df["category"] = (df["subject"].astype(str) + " " + df["body"].astype(str)).apply(label_email)

# Create text column
df["text"] = (df["subject"].astype(str) + " " + df["body"].astype(str)).apply(clean_text)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(df["text"], df["category"], test_size=0.3, random_state=42)

# TF-IDF vectorizer
vectorizer = TfidfVectorizer(stop_words="english")
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Train Logistic Regression model
clf = LogisticRegression(max_iter=1000)
clf.fit(X_train_tfidf, y_train)

# Evaluate
y_pred = clf.predict(X_test_tfidf)
print("Classification Report:\\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\\n", confusion_matrix(y_test, y_pred))

# Save model & vectorizer
with open("models/classifier.pkl", "wb") as f:
    pickle.dump(clf, f)

with open("models/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ Model and vectorizer saved in models/")
