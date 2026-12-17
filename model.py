import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# Sample email dataset
data = {
    "email": [
        "Win a free prize now",
        "Claim your free money",
        "Congratulations you won a lottery",
        "Get a free gift today",
        "Meeting scheduled for tomorrow",
        "Please send the project report",
        "Let's discuss the assignment",
        "Your class starts at 10 AM",
        "Click here to win cash",
        "Please check your email"
    ],
    "label": [
        "Spam", "Spam", "Spam", "Spam",
        "Not Spam", "Not Spam", "Not Spam",
        "Not Spam", "Spam", "Not Spam"
    ]
}

df = pd.DataFrame(data)

# Create machine learning pipeline
model = Pipeline([
    ("vectorizer", CountVectorizer()),
    ("classifier", MultinomialNB())
])

# Train model
model.fit(df["email"], df["label"])

def predict_email(email):
    prediction = model.predict([email])
    return prediction[0]