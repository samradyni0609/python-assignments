import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_auc_score
import joblib


os.makedirs("models", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# Step 1: Load Dataset
# -----------------------------
df = pd.read_csv("bank_marketing.csv", sep=';')

print("First 5 rows:\n", df.head())
print("\nDataset Info:\n")
print(df.info())

# -----------------------------
# Step 2: Data Cleaning
# -----------------------------
df = df.replace("unknown", np.nan)
df = df.dropna()

# -----------------------------
# Step 3: Encoding
# -----------------------------
le = LabelEncoder()
for col in df.select_dtypes(include='object').columns:
    df[col] = le.fit_transform(df[col])

# -----------------------------
# Step 4: Split Features & Target
# -----------------------------
X = df.drop("y", axis=1)
y = df["y"]

# -----------------------------
# Step 5: Scaling
# -----------------------------
scaler = StandardScaler()
X = scaler.fit_transform(X)

# -----------------------------
# Step 6: Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# Step 7: Train Models
# -----------------------------
models = {
    "Logistic Regression": LogisticRegression(),
    "KNN": KNeighborsClassifier(n_neighbors=1),
    "Random Forest": RandomForestClassifier()
}

for name, model in models.items():
    print(f"\nTraining {name}...")
    model.fit(X_train, y_train)

    # Save model
    filename = f"models/{name.replace(' ', '_')}.pkl"
    joblib.dump(model, filename)

# -----------------------------
# Step 8: Evaluation
# -----------------------------
for name, model in models.items():
    print(f"\nEvaluating {name}...")

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    print("Accuracy:", acc)

    print("Classification Report:\n", classification_report(y_test, y_pred))

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True)
    plt.title(f"{name} Confusion Matrix")
    plt.savefig(f"outputs/{name.replace(' ', '_')}_cm.png")
    plt.clf()

    # ROC-AUC (only if binary)
    try:
        y_prob = model.predict_proba(X_test)[:, 1]
        roc = roc_auc_score(y_test, y_prob)
        print("ROC-AUC Score:", roc)
    except:
        print("ROC-AUC not available for this model")

print("\n All tasks completed successfully!")