import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt

n = int(input("Enter no of random numbers: "))
k = int(input("Enter no of classes: "))

numbers = np.random.rand(n)

observed = np.zeros(k, dtype=int)

for number in numbers:
    i = int(number * k)
    observed[i] += 1

expected = n / k

chi = np.sum((observed - expected) ** 2 / expected)

df = k - 1
critical = stats.chi2.ppf(0.95, df)

print("Observed frequency:", observed)
print("Expected frequency:", expected)
print("Chi-Square value:", chi)
print("Degrees of freedom:", df)
print("Critical value:", critical)

if chi <= critical:
    print("Decision: Fail to reject H0.")
    print("The random numbers are uniformly distributed.")
else:
    print("Decision: Reject H0")
    print("The random numbers are not uniformly distributed.")

plt.bar(range(1, k + 1), observed)
plt.axhline(expected, linestyle="--", label="Expected Frequency")
plt.xlabel("Class")
plt.ylabel("Frequency")
plt.title("Chi-Square Goodness of Fit")
plt.legend()
plt.grid()
plt.show()