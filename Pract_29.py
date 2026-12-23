#Experiment 29: Write a Python program to calculate the accuracy of a classifier using a confusion matrix (True Positive, True Negative, False Positive, False Negative) and display the accuracy percentage.

# Accuracy Calculation Using Confusion Matrix

TP = 80
TN = 50
FP = 10
FN = 10

accuracy = (TP + TN) / (TP + TN + FP + FN)

print("Accuracy =", accuracy * 100, "%")