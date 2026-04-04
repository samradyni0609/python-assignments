import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import VotingClassifier

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

import joblib


os.makedirs("models", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# Part 1: Data Preprocessing
# -----------------------------
fake = pd.read_csv("fake.csv")
true = pd.read_csv("true.csv")


fake["label"] = 0
true["label"] = 1


df = pd.concat([fake, true], ignore_index=True)

df = df.dropna()


df["content"] = df["title"] + " " + df["text"]

X = df["content"]
y = df["label"]

print("Dataset size:", df.shape)

# -----------------------------
# Part 2: Feature Extraction
# -----------------------------
tfidf = TfidfVectorizer(stop_words='english', max_df=0.7)
X = tfidf.fit_transform(X)

# -----------------------------
# Part 3: Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# Part 4: Models
# -----------------------------
lr = LogisticRegression()
dt = DecisionTreeClassifier()


voting_hard = VotingClassifier(
    estimators=[('lr', lr), ('dt', dt)],
    voting='hard'
)

voting_soft = VotingClassifier(
    estimators=[('lr', lr), ('dt', dt)],
    voting='soft'
)

models = {
    "Logistic Regression": lr,
    "Decision Tree": dt,
    "Voting Hard": voting_hard,
    "Voting Soft": voting_soft
}


for name, model in models.items():
    print(f"\nTraining {name}...")
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    print("Accuracy:", acc)

    print("Classification Report:\n", classification_report(y_test, y_pred))

    joblib.dump(model, f"models/{name.replace(' ', '_')}.pkl")   #plt.show()

   
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True)
    plt.title(f"{name} Confusion Matrix")
    plt.savefig(f"outputs/{name.replace(' ', '_')}_cm.png")
    plt.clf()

print("\n All models trained and evaluated!")