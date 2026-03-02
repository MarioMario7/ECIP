# -*- coding: utf-8 -*-
"""
Created on Mon Mar  2 18:32:05 2026

@author: Darwizzy
"""

import numpy as np
import matplotlib.pyplot as plt

T = 50
x0 = 0

x = np.zeros(T + 1)
x[0] = x0

for t in range(T):
    x[t + 1] = x[t] + 1

noise = np.random.normal(0, 2, T + 1)
y = x + noise

time = np.arange(T + 1)

plt.figure()
plt.plot(time, x, label="True State")
plt.plot(time, y, linestyle="--", marker="o", label="Noisy Observations")
plt.xlabel("t")
plt.ylabel("x(t)")
plt.legend()
plt.grid(True)
plt.show()
