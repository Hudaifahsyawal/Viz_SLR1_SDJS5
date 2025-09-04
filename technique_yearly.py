import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# Catmull–Rom spline (centripetal) - versi aman
# ---------------------------
def catmull_rom_spline(x, y, points_per_seg=40, alpha=0.5, eps=1e-9):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    # pastikan x urut naik
    order = np.argsort(x)
    x, y = x[order], y[order]

    P = np.column_stack([x, y])

    # titik hantu via refleksi
    p_start = 2*P[0] - P[1]
    p_end   = 2*P[-1] - P[-2]
    P = np.vstack([p_start, P, p_end])

    def tj(ti, pi, pj):
        d = np.linalg.norm(pj - pi)
        return ti + max(d, eps)**alpha

    xs, ys = [], []
    for i in range(len(P) - 3):
        p0, p1, p2, p3 = P[i], P[i+1], P[i+2], P[i+3]
        t0 = 0.0
        t1 = tj(t0, p0, p1)
        t2 = tj(t1, p1, p2)
        t3 = tj(t2, p2, p3)

        t = np.linspace(t1, t2, points_per_seg)

        A1 = ((t1 - t)[:,None]/(t1 - t0 + eps))*p0 + ((t - t0)[:,None]/(t1 - t0 + eps))*p1
        A2 = ((t2 - t)[:,None]/(t2 - t1 + eps))*p1 + ((t - t1)[:,None]/(t2 - t1 + eps))*p2
        A3 = ((t3 - t)[:,None]/(t3 - t2 + eps))*p2 + ((t - t2)[:,None]/(t3 - t2 + eps))*p3
        B1 = ((t2 - t)[:,None]/(t2 - t0 + eps))*A1 + ((t - t0)[:,None]/(t2 - t0 + eps))*A2
        B2 = ((t3 - t)[:,None]/(t3 - t1 + eps))*A2 + ((t - t1)[:,None]/(t3 - t1 + eps))*A3
        C  = ((t2 - t)[:,None]/(t2 - t1 + eps))*B1 + ((t - t1)[:,None]/(t2 - t1 + eps))*B2

        xs.append(C[:, 0]); ys.append(C[:, 1])

    return np.concatenate(xs), np.concatenate(ys)

# ---------------------------
# Data
# ---------------------------
data = {
    "Year": [2020, 2021, 2022, 2023, 2024, 2025],
    "Meta Heuristic": [4, 4, 1, 5, 9, 8],
    "Reinforcement Learning": [0, 1, 1, 1, 3, 6],
    "Hyper Heuristic": [0, 1, 1, 1, 3, 1],
    "Heuristic": [0, 1, 0, 0, 3, 1],
    "Machine Learning": [1, 0, 1, 0, 1, 2],
    "Game Theory": [1, 0, 0, 0, 0, 0],
    "Hybrid": [1, 2, 1, 1, 4, 4]
}
df = pd.DataFrame(data)

# ====== Set font ke Calibri ======
plt.rcParams["font.family"] = "Calibri"

# ---------------------------
# Plot (scatter + smooth curve) pakai tab10
# ---------------------------
plt.figure(figsize=(10, 7))
x = df["Year"].values

colors = plt.cm.tab20.colors  # palet default tab10
for i, col in enumerate(df.columns[1:]):
    y = df[col].values
    c = colors[i % len(colors)]  # ambil warna siklus

    # titik data asli
    plt.scatter(x, y, s=35, color=c, zorder=3)

    # seri konstan → garis lurus; selain itu → kurva Catmull–Rom
    if np.ptp(y) == 0:
        plt.plot(x, y, linewidth=2.5, color=c, label=col, zorder=2)
    else:
        xs, ys = catmull_rom_spline(x, y, points_per_seg=40, alpha=0.5)
        plt.plot(xs, ys, linewidth=2.5, color=c, label=col, zorder=2)

# Styling
plt.title("Scheduling Technique per Year", fontsize=24, fontweight="bold")
plt.xticks(x, fontsize=16)
plt.yticks(fontsize=16)
plt.ylim(bottom=-1)
plt.grid(True, linestyle="--", alpha=0.35)

# Hilangkan garis atas dan kanan
ax = plt.gca()
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.legend(loc="upper left", ncol=2, frameon=False, fontsize=18)
plt.tight_layout()
plt.show()
