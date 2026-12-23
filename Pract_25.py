#Experiment 25: Write a Python program (using scikit-learn or NumPy) to compute probabilities using the Naive Bayes Classification approach for a small dataset.

import pandas as pd
from sklearn.naive_bayes import GaussianNB

# Step 1: Create Dataset
data = {
    'Study_Hours': [2, 3, 4, 5, 6, 7, 8, 9],
    'Result': ['Fail', 'Fail', 'Fail', 'Pass',
               'Pass', 'Pass', 'Pass', 'Pass']
}

df = pd.DataFrame(data)

# Step 2: Separate Input and Output
X = df[['Study_Hours']]
y = df['Result']

# Step 3: Train Naive Bayes Model
model = GaussianNB()
model.fit(X, y)

# Step 4: Take New Student Input
hours = float(input("Enter Study Hours: "))

new_student = pd.DataFrame(
    [[hours]], columns=['Study_Hours']
)

# Step 5: Predict Result
prediction = model.predict(new_student)

# Step 6: Calculate Probabilities
probability = model.predict_proba(new_student)

print("\nPredicted Result:", prediction[0])

print("\nClass Probabilities:")

for result, prob in zip(model.classes_, probability[0]):
    print(result, ":", round(prob * 100, 2), "%")
