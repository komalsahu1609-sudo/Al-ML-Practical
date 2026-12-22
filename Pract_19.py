# Bayes' Theorem

total = 1000
sick = 100
healthy = 900

positive_sick = 90
positive_healthy = 45

# Prior Probability
prior = sick / total

# Conditional Probability
conditional = positive_sick / sick

# Probability of Positive Test in Healthy People
healthy_conditional = positive_healthy / healthy

# Evidence using Total Probability Formula
evidence = (conditional * prior) + (healthy_conditional * (healthy / total))

# Posterior Probability
posterior = (conditional * prior) / evidence

print("Prior Probability:", prior)
print("Conditional Probability:", conditional)
print("Evidence:", evidence)
print("Posterior Probability:", posterior)

