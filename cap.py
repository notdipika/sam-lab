import numpy as np
import matplotlib.pyplot as plt

R = float(input("Enter Resistance R (Ohm): "))
C = float(input("Enter Capacitance C (F): "))
q0 = float(input("Enter Initial Charge q0 (C): "))
tf = float(input("Enter Final Time tf (s): "))
h = float(input("Enter Step Size h: "))

t = np.arange(0, tf + h, h)

q = np.zeros(len(t))
q[0] = q0

def f(t, q):
    return -q / (R * C)

for i in range(len(t) - 1):
    k1 = h * f(t[i], q[i])
    k2 = h * f(t[i] + h/2, q[i] + k1/2)
    q[i + 1] = q[i] + k2

q_exact = q0 * np.exp(-t / (R * C))

print("\nRC Circuit Discharging\n")

print("Time(s)\tRK2 Charge(C)\tAnalytical Charge(C)")

for i in range(len(t)):
    print(f"{t[i]:.2f}\t{q[i]:.6f}\t\t{q_exact[i]:.6f}")

plt.figure(figsize=(8,5))
plt.plot(t, q, 'bo-', label='RK2 Solution')
plt.plot(t, q_exact, 'r--', label='Analytical Solution')

plt.title("RC Circuit Discharging")
plt.xlabel("Time (s)")
plt.ylabel("Charge q(t) (C)")
plt.legend()
plt.grid(True)

plt.show()