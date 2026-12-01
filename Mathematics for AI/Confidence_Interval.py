# Confidence Interval
# Today we'll learn Confidence Intervals, an important statistics concept used in data analysis and machine learning.
# What is a Confidence Interval?
# A confidence interval (CI) gives a range of values that is likely to contain the true population value.
import numpy as np
sample_mean = 70
std = 10
n = 100
z = 1.96

margin_error = z * (std / np.sqrt(n))
lower = sample_mean - margin_error
upper = sample_mean + margin_error

print("Margin of Error: ", margin_error)
print("Confidence Interval: ")
print(lower,"to",upper)