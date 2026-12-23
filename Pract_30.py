#Experiment 30: Write a Python program to implement a simple distance-based or rule-based classification algorithm for a Loan Approval system and evaluate it using precision, recall, and F1-score.

# Loan Approval Classification

from sklearn.metrics import precision_score, recall_score, f1_score

actual = [1, 1, 0, 0, 1]
predicted = []

income = [50000, 40000, 20000, 15000, 60000]

for i in income:
    if i >= 30000:
        predicted.append(1)
    else:
        predicted.append(0)

print("Loan Approval:", predicted)
print("Precision:", precision_score(actual, predicted))
print("Recall:", recall_score(actual, predicted))
print("F1 Score:", f1_score(actual, predicted))