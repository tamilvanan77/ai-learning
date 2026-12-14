
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score
import pandas as pd

# Dataset
experience = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
              2, 4, 6, 8, 3]

performance = [45, 50, 55, 60, 65, 70, 75, 85, 90, 95,
               48, 62, 78, 88, 52]

projects = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8,
            1, 3, 5, 7, 2]

salary_increase = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1,
                   0, 0, 1, 1, 0]

# Create DataFrame
df = pd.DataFrame({
    "experience": experience,
    "performance": performance,
    "projects": projects,
    "salary_increase": salary_increase
})

# Features and target
x = df[["experience", "performance", "projects"]].to_numpy()
y = df["salary_increase"].to_numpy()

# Train-test split
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

# Feature scaling
scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

# Create and train SVM model
model = SVC(kernel="linear")
model.fit(x_train, y_train)

# Model prediction
y_pred = model.predict(x_test)

# Model evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# New employee prediction
experience = int(input("Enter your experience: "))
performance = int(input("Enter the performance score: "))
projects = int(input("Enter the projects completed: "))

new_employee = scaler.transform([
    [experience, performance, projects]
])

prediction = model.predict(new_employee)

if prediction[0] == 1:
    print("Salary Increase")
else:
    print("No Salary Increase")
