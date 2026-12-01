students = ["Arun", "Bala", "Charan", "Deepak", "Ezhil",
            "Farhan", "Gokul", "Hari", "Irfan", "Karthik"]

marks = [85, 45, 92, 35, 76, 60, 88, 55, 40, 95]

attendance = [90, 65, 95, 50, 80, 75, 92, 70, 60, 98]

import numpy as np

print(f"Average Marks: {np.mean(marks)}")
print(f"Maximum Marks :{np.max(marks)}")
print(f"Minimum Marks :{np.min(marks)}")
print(f"Tatal Marks :{np.sum(marks)}")
print(f"Highest Student Score :{np.argmax(marks)}")

for mark in marks:
    count=0
    if mark>=50:
        count+=1

print(f"Pass student count : {count}")

import pandas as pd

df=pd.DataFrame({'Students': students, 'Marks': marks, 'Attendance': attendance})

print(df)

def highest_scored(df):
    student=[]
    for mark in df['Marks']:
        if mark >= 50:
            student.append(df[df['Marks']==mark]['Students'].values[0])
    return student

print(f"Highest Scored Students : {highest_scored(df)}")

average_marks = df['Attendance'].mean()
print(f"Average Attendance: {average_marks}")

df = df.sort_values(by="Marks", ascending=False, ignore_index=True)
print(df)

import matplotlib.pyplot as plt

plt.bar(students, marks)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

plt.plot(students, attendance)
plt.title("Student Attendance")
plt.xlabel("Students")
plt.ylabel("Attendance")
plt.show()

plt.hist(marks,bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
