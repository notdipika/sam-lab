import numpy as np
import matplotlib.pyplot as plt

N = int(input("Enter number of steps: "))
T = int(input("Enter number of trials: "))

directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

x = [0]
y = [0]

for i in range(N):
    dx, dy = directions[np.random.randint(4)]
    x.append(x[-1] + dx)
    y.append(y[-1] + dy)

distances = []

for i in range(T):
    px = 0
    py = 0

    for j in range(N):
        dx, dy = directions[np.random.randint(4)]
        px += dx
        py += dy

    distances.append(np.sqrt(px**2 + py**2))

mean = np.mean(distances)
std = np.std(distances)

print("\nFinal Position:", (x[-1], y[-1]))
print("Final Distance:", np.sqrt(x[-1]**2 + y[-1]**2))
print("Mean Distance:", mean)
print("Standard Deviation:", std)

plt.plot(x, y)
plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.title("2D Random Walk")
plt.grid()
plt.axis("equal")
plt.show()