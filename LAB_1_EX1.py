import numpy as np
import matplotlib.pyplot as plt

T = 50

x0 = 0

x = np.zeros(T + 1)
x[0] = x0

print(f"t = 0, x(0) = {x[0]}")

# gen and print state evolution
for t in range(T):
    x[t + 1] = x[t] + 1
    print(f"t = {t+1}, x({t+1}) = {x[t+1]}")

time = np.arange(T + 1)

plt.figure()
plt.plot(time, x)
plt.xlabel("t")
plt.ylabel("x(t)")
plt.grid(True)
plt.show()
