import numpy as np
import matplotlib.pyplot as plt

zeta = float(input("Enter Damping Ratio (ζ): "))
wn = float(input("Enter Natural Frequency (ωn): "))
f = float(input("Enter External Input (f): "))
x0 = float(input("Enter Initial Displacement (m): "))
v0 = float(input("Enter Initial Velocity (m/s): "))
tf = float(input("Enter Final Time (s): "))
h = float(input("Enter Step Size: "))

t = np.arange(0, tf + h, h)

x = np.zeros(len(t))
v = np.zeros(len(t))

x[0] = x0
v[0] = v0

def dxdt(x, v):
    return v

def dvdt(x, v):
    return wn**2 * f - 2 * zeta * wn * v - wn**2 * x

# RK2 Method
for i in range(len(t)-1):

    k1x = h * dxdt(x[i], v[i])
    k1v = h * dvdt(x[i], v[i])

    k2x = h * dxdt(
        x[i] + k1x/2,
        v[i] + k1v/2
    )

    k2v = h * dvdt(
        x[i] + k1x/2,
        v[i] + k1v/2
    )

    x[i+1] = x[i] + k2x
    v[i+1] = v[i] + k2v

print("\nTime\tDisplacement\tVelocity")

for i in range(len(t)):
    print(f"{t[i]:.2f}\t{x[i]:.6f}\t{v[i]:.6f}")

# Plot
plt.plot(t, x, 'bo-', label='Displacement')
plt.title("Spring-Mass-Damper System (RK2)")
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.grid(True)
plt.legend()
plt.show