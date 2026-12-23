#Experiment 27: Write a Python program for Student Exam Performance Prediction using attendance and internal assessment scores (rule-based or simple classifier).

import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Step 1: Create Dataset
data = {
    'Attendance': [90, 85, 70, 60, 95, 50, 80, 65],
    'Internal_Marks': [28, 25, 20, 12, 29, 10, 22, 15],
    'Result': ['Pass', 'Pass', 'Pass', 'Fail',
               'Pass', 'Fail', 'Pass', 'Fail']
}

df = pd.DataFrame(data)

# Step 2: Select Input and Output
X = df[['Attendance', 'Internal_Marks']]
y = df['Result']

# Step 3: Train Model
model = DecisionTreeClassifier()
model.fit(X, y)

# Step 4: Take Student Details
attendance = float(input("Enter Attendance: "))
marks = float(input("Enter Internal Marks: "))

# Step 5: Predict Result
new_student = pd.DataFrame(
    [[attendance, marks]],
    columns=['Attendance', 'Internal_Marks']
)

prediction = model.predict(new_student)

print("Predicted Student Result:", prediction[0])