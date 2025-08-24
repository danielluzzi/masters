import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np



def randrange(n, vmin, vmax):
    """
    Helper function to make an array of random numbers having shape (n, )
    with each number distributed Uniform(vmin, vmax).
    """
    return (vmax - vmin)*np.random.rand(n) + vmin

fig = plt.figure()
ax = fig.add_subplot(projection='3d')

n = 100

# For each set of style and range settings, plot n random points in the box
# defined by x in [23, 32], y in [0, 100], z in [zlow, zhigh].
xs = [2, 3,4,6,7,8]
ys = [1, 1, 1 ,1 ,1 ,1]
zs = [1, 1.01, 1.01, 1.01, 1.05, 1.08]
ax.scatter(xs, ys, zs)

xs1 = np.arange(2, 8, 0.01)
len(xs1)
ys1 = zarray = np.ones(len(xs1))
zs1 = zarray = np.ones(len(xs1))
ax.scatter(xs1, ys1, zs1)


ax.set_xlabel('X Label')
ax.set_ylabel('Y Label')
ax.set_zlabel('Tensão (p.u.)')
ax.set_xlim(0, 10)
ax.set_ylim(0, 1.5)
ax.set_zlim(0, 1.1)

ax.plot([1,10],[1,1]  ,  linewidth=22)
plt.show()




