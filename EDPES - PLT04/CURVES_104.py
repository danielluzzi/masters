import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

# Original data
X_original = np.array([1, 2, 3, 3.5, 4, 5, 6, 10, 15, 100])
Y_original = np.array([0.51, 0.16, 0.07, 0.045, 0.027, 0.019, 0.0155, 0.012, 0.011, 0.011])

# Convert to log space
log_X = np.log10(X_original)
log_Y = np.log10(Y_original)

# Interpolator in log-log space
log_interp = interp1d(log_X, log_Y)

# Get 3 interpolated points between each original pair
X_interp_log = []
for i in range(len(log_X) - 1):
    segment = np.linspace(log_X[i], log_X[i+1], 5)[1:-1]  # 3 inner points
    X_interp_log.extend(segment)

X_interp_log = np.array(X_interp_log)
Y_interp_log = log_interp(X_interp_log)

# Convert back to normal scale
X_interp = 10 ** X_interp_log
Y_interp = 10 ** Y_interp_log

# Create table with just interpolated points
df_table = pd.DataFrame({
    'X (Interpolated)': X_interp,
    'Y (Interpolated)': Y_interp
}).round(6)

# 📊 Display the interpolated table
print("Interpolated Points:")
print(df_table)

# --- Plot original, interpolated, and smooth curve ---
plt.figure(figsize=(8,5))

# Original points
plt.scatter(X_original, Y_original, color='blue', label='Original Data', zorder=3)

# Interpolated points
plt.scatter(X_interp, Y_interp, color='orange', label='Interpolated (3 between each)', s=30, zorder=2)

# Combined smooth line for context
X_all = np.concatenate((X_original, X_interp))
Y_all = np.concatenate((Y_original, Y_interp))
sorted_idx = np.argsort(X_all)
X_all = X_all[sorted_idx]
Y_all = Y_all[sorted_idx]
plt.plot(X_all, Y_all, color='gray', linestyle='--', label='Interpolated Curve', zorder=1)

# Log scales
plt.xscale('log')
plt.yscale('log')
plt.xlabel('X (log scale)')
plt.ylabel('Y (log scale)')
plt.title('Log-Log Interpolation (3 Points Between Each Original Pair)')
plt.grid(True, which='both', linestyle='--', linewidth=0.5)
plt.legend()
plt.tight_layout()
plt.show()
