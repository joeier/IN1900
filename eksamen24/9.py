# a)
class Diff:

    def __init__(self, f, h=1e-4):
        self.f = lambda x : (f(x+h) - f(x)) / h

    def __call__(self, x):
        return self.f(x)

# b)
import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return np.sin(2 * np.pi * x)

df = Diff(f)

N = 1000
x_vals = np.linspace(0, 1, N)
f_vals, df_vals = np.zeros(N), np.zeros(N)

for i, x in enumerate(x_vals):
    f_vals[i] = f(x)
    df_vals[i] = df(x)

plt.plot(x_vals, f_vals)
plt.plot(x_vals, df_vals)
plt.grid()
plt.show()
