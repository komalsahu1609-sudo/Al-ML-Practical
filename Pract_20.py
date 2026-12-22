# Given probabilities
call1 = 0.90
call2 = 0.70
alarm = 0.001
no_burglary = 0.999
no_earthquake = 0.998

# BBN formula
result = call1 * call2 * alarm * no_burglary * no_earthquake

# Display result
print("Joint Probability =", result)
print("Percentage =", result * 100, "%")
