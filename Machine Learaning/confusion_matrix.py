
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import (
    confusion_matrix, f1_score, precision_score,
    classification_report, recall_score,
    ConfusionMatrixDisplay, accuracy_score
)
import matplotlib.pyplot as plt

transaction_amount = [
    100, 250, 500, 1000, 1500,
    200, 300, 700, 1200, 2000,
    150, 400, 800, 1800, 2500,
    120, 350, 900, 1600, 2200
]

transaction_frequency = [
    1, 2, 3, 8, 10,
    1, 2, 4, 9, 12,
    1, 3, 5, 11, 13,
    1, 2, 6, 10, 14
]

account_age_days = [
    500, 400, 300, 20, 10,
    450, 350, 250, 15, 5,
    600, 320, 200, 12, 3,
    550, 380, 180, 8, 2
]

fraud = [
    0, 0, 0, 1, 1,
    0, 0, 0, 1, 1,
    0, 0, 0, 1, 1,
    0, 0, 0, 1, 1
]

df = pd.DataFrame({
    "transaction_amount": transaction_amount,
    "transaction_frequency": transaction_frequency,
    "account_age_days": account_age_days,
    "fraud": fraud
})

x = df[["transaction_amount", "transaction_frequency",
        "account_age_days"]].to_numpy()

y = df["fraud"].to_numpy()

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42 , stratify=y
)

model = GaussianNB()
model.fit(x_train, y_train)

prediction = model.predict(x_test)

cm = confusion_matrix(y_test, prediction)

print("Confusion Matrix:\n", cm)
print("Accuracy:", accuracy_score(y_test, prediction))
print("Precision:", precision_score(y_test, prediction))
print("Recall:", recall_score(y_test, prediction))
print("F1 Score:", f1_score(y_test, prediction))
print("Classification Report:\n",
      classification_report(y_test, prediction))

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Not Fraud", "Fraud"]
)

disp.plot()
plt.title("Fraud Detection Confusion Matrix")
plt.show()
