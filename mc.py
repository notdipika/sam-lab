import numpy as np
import matplotlib.pyplot as plt

n = int(input("Enter number of points: "))

x = np.random.rand(n)
y = np.random.rand(n)

inside = x**2 + y**2 <= 1
count = np.sum(inside)

pi = 4 * count / n
error = abs(np.pi - pi)
percent_error = (error / np.pi) * 100

print("Points inside circle:", count)
print("Estimated value of pi:", pi)
print("Absolute error:", error)
print("Percentage error:", percent_error, "%")

theta = np.linspace(0, np.pi / 2, 100)

plt.scatter(x[inside], y[inside], s=5)
plt.scatter(x[~inside], y[~inside], s=5)
plt.plot(np.cos(theta), np.sin(theta))

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Monte Carlo Simulation for Pi")
plt.axis("equal")
plt.grid()
plt.show()