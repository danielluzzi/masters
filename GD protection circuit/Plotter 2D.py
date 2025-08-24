import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd




fig = plt.figure(figsize=(8, 6))

xs = [2, 3,4,6,7,8]
ys = [1, 1, 1 ,1 ,1 ,1]
sizes = [1, 1.01, 1.01, 1.01, 1.05, 1.08]
color = ['green', 'green', 'green', 'green', 'yellow', 'red']


ypoints = np.array([1,1])

plt.scatter(xs, ys, color=color, alpha=1, zorder=2)
plt.plot(xs,ys, linestyle = '-', zorder=1, color='black')
# len(xs1)
# ys1 = zarray = np.ones(len(xs1))
# zs1 = zarray = np.ones(len(xs1))
# ax.scatter(xs1, ys1, zs1)


plt.xlabel("X-axis")
plt.ylabel("Y-axis")
# plt.set_xlim(0, 10)
# plt.set_ylim(0, 1.5)

# ax.plot([1,10],[1,1]  ,  linewidth=22)
plt.show()


# plt.figure(figsize=(8, 6))
# plt.scatter(x, y, s=sizes, alpha=0.5)


