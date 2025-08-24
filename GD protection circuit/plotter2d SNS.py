import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd


data = \
    {'xs': [2, 3,4,6,7,8], 'ys':[1, 1, 1 ,1 ,1 ,1], 'color':[1, 1.01, 1.01, 1.01, 1.05, 1.08]}
df = pd.DataFrame(data=data)
df
plt.figure(figsize=[12,4])

color_labels = df['color'].unique()
plt.scatter(data=df, x="xs", y="ys")
