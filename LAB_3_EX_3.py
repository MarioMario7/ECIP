import numpy as np
import matplotlib.pyplot as plt

T = 50
x0 = 0

x = np.zeros(T + 1)
x[0] = x0
for t in range(T):
    x[t + 1] = x[t] + 1

y = x + np.random.normal(0, 2, T + 1)

window = 5
kernel = np.ones(window) / window
pad = window // 2
y_pad = np.pad(y, (pad, pad), mode="reflect")
y_est = np.convolve(y_pad, kernel, mode="valid")

time = np.arange(T + 1)

plt.figure()
plt.plot(time, x, label="True State")
plt.plot(time, y, linestyle="--", marker="o", label="Noisy Observations")
plt.plot(time, y_est, linewidth=2, label="Moving Average Estimate")
plt.xlabel("t")
plt.ylabel("x(t)")
plt.legend()
plt.grid(True)
plt.show()