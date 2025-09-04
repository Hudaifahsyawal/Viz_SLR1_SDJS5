import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# =========================
# Global font (opsional)
# =========================
mpl.rcParams["font.family"] = "Calibri"

# =========================
# Catmull–Rom spline (aman)
# =========================
def catmull_rom_spline(x, y, points_per_seg=40, alpha=0.5, eps=1e-9):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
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

        xs.append(C[:,0]); ys.append(C[:,1])

    return np.concatenate(xs), np.concatenate(ys)

# =========================
# Data untuk subplot kiri (Donut)
# =========================
labels_donut = [
    "Meta Heuristic",
    "Reinforcement \nLearning",
    "Hyper Heuristic",
    "Heuristic",
    "Machine \nLearning",
    "Game Theory",
    "Hybrid"
]
papers_donut = [31, 12, 7, 5, 5, 1, 12]
colors_donut = plt.cm.Pastel1.colors  # pastel

# Autopct: persen dihitung dari 46 (out of 46)
total_left = sum(papers_donut)
def fmt_out_of_46(p):
    # konversi p (persentase terhadap total_left) menjadi nilai slice
    value = int(round(p * total_left / 100.0))
    if p <= 3 or value == 0:  # tetap saring slice sangat kecil agar tidak padat
        return ""
    ratio_percent = (value / 46) * 100
    return f"{ratio_percent:.0f}%\n({value})"

# =========================
# Data untuk subplot kanan (Line smooth)
# =========================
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

# =========================
# Figure 1x2 subplots
# =========================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7), gridspec_kw={'width_ratios': [2, 3]})

# ----- Subplot kiri: Donut (persen out of 46) -----
wedges, texts, autotexts = ax1.pie(
    papers_donut,
    labels=labels_donut,
    colors=colors_donut,
    autopct=fmt_out_of_46,
    startangle=50,
    pctdistance=0.75,
    textprops={"fontsize": 20},
)
centre_circle = plt.Circle((0, 0), 0.60, fc="white")
ax1.add_artist(centre_circle)

for at in autotexts:
    at.set_fontsize(20)
    at.set_fontweight("bold")

# Title + catatan di tengah donut
ax1.text(0, 0.1, "Scheduling \nTechniques",
         ha="center", va="center",
         fontsize=24, fontweight="bold")
ax1.text(0, -0.18, "Percentage is \ncalculated out of 46\n(total articles in cluster 1)",
         ha="center", va="center", fontsize=15, color="black", fontweight="bold")
ax1.axis("equal")

# ----- Subplot kanan: Scatter + smooth curve -----
x = df["Year"].values
palette = plt.cm.tab20.colors  # banyak warna

for i, col in enumerate(df.columns[1:]):
    y = df[col].values
    c = palette[i % len(palette)]
    # scatter titik asli
    ax2.scatter(x, y, s=35, color=c, zorder=3)
    # garis halus (atau lurus bila konstan)
    if np.ptp(y) == 0:
        ax2.plot(x, y, linewidth=2.5, color=c, label=col, zorder=2)
    else:
        xs, ys = catmull_rom_spline(x, y, points_per_seg=40, alpha=0.5)
        ax2.plot(xs, ys, linewidth=2.5, color=c, label=col, zorder=2)

ax2.set_title("Scheduling Technique per Year", fontsize=24, fontweight="bold")
ax2.set_xticks(x)
ax2.tick_params(axis="x", labelsize=18)
ax2.tick_params(axis="y", labelsize=18)
ax2.set_ylim(bottom=-1)
ax2.grid(True, linestyle="--", alpha=0.35)
# Hilangkan garis atas & kanan
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.legend(loc="upper left", ncol=2, frameon=False, fontsize=18, title="")

# ----- Layout & simpan -----
plt.tight_layout()
fig.savefig("fig Technique distribution.pdf", format="pdf", bbox_inches="tight", pad_inches=0)
plt.show()
