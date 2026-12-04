import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree


def train_and_predict_student():
    hours_studied = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                     2, 4, 6, 8, 10]
    attendance = [40, 45, 50, 55, 60, 65, 70, 75, 80, 90,
                  42, 58, 68, 78, 95]
    previous_marks = [30, 35, 40, 45, 50, 55, 60, 65, 75, 85,
                      32, 48, 58, 70, 90]
    result = [0, 0, 0, 0, 1, 1, 1, 1, 1, 1,
              0, 0, 1, 1, 1]

    feature_names = ["Hours Studied", "Attendance", "Previous Marks"]
    df = pd.DataFrame({
        "Hours Studied": hours_studied,
        "Attendance": attendance,
        "Previous Marks": previous_marks,
        "Result": result,
    })

    x = df[feature_names].to_numpy()
    y = df["Result"].to_numpy()
    train_x, test_x, train_y, test_y = train_test_split(
        x, y, test_size=0.2, random_state=42
    )

    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(train_x, train_y)

    h_studied = float(input("Enter the study hours: "))
    attend = float(input("Enter the attendance percentage: "))
    mark = float(input("Enter the previous marks: "))
    prediction = model.predict([[h_studied, attend, mark]])

    print("\nStudent Pass/Fail Prediction")
    print("Prediction:", "PASS" if prediction[0] == 1 else "FAIL")
    print("Accuracy:", round(accuracy_score(test_y, model.predict(test_x)) * 100, 2), "%")
    print("Confusion Matrix:")
    print(confusion_matrix(test_y, model.predict(test_x)))

    plot_decision_tree(model, feature_names, "Student Result Decision Tree")


def train_and_predict_loan():
    income = [20000, 25000, 30000, 35000, 40000,
              45000, 50000, 55000, 60000, 65000,
              22000, 32000, 42000, 52000, 62000]
    credit_score = [400, 450, 500, 550, 600,
                    650, 700, 750, 800, 850,
                    420, 520, 620, 720, 820]
    loan_amount = [500000, 450000, 400000, 350000, 300000,
                   250000, 200000, 180000, 150000, 100000,
                   480000, 380000, 280000, 220000, 130000]
    approved = [0, 0, 0, 0, 1,
                1, 1, 1, 1, 1,
                0, 0, 1, 1, 1]

    feature_names = ["Income", "Credit Score", "Loan Amount"]
    df = pd.DataFrame({
        "Income": income,
        "Credit Score": credit_score,
        "Loan Amount": loan_amount,
        "Approved": approved,
    })

    x = df[feature_names].to_numpy()
    y = df["Approved"].to_numpy()
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42
    )

    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(x_train, y_train)

    income_amount = float(input("Enter your income: "))
    credit = float(input("Enter your credit score: "))
    loan = float(input("Enter your loan amount: "))
    prediction = model.predict([[income_amount, credit, loan]])

    print("\nCustomer Loan Approval Prediction")
    print("Prediction:", "APPROVED" if prediction[0] == 1 else "REJECTED")
    print("Accuracy:", round(accuracy_score(y_test, model.predict(x_test)) * 100, 2), "%")
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, model.predict(x_test)))

    plot_decision_tree(model, feature_names, "Loan Approval Decision Tree")


def plot_decision_tree(model, feature_names, title):
    plt.figure(figsize=(12, 7))
    plot_tree(
        model,
        filled=True,
        feature_names=feature_names,
        class_names=["No", "Yes"],
        rounded=True,
    )
    plt.title(title)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    train_and_predict_student()
    train_and_predict_loan()
