import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib import colors as mcolors

# =========================
# Setup font (opsional)
# =========================
mpl.rcParams["font.family"] = "Calibri"

# =========================
# Helper: gelapkan warna
# =========================
def darken(hex_color, factor=0.6):
    r, g, b = mcolors.to_rgb(hex_color)
    return (r*factor, g*factor, b*factor)

# =========================
# Data 1: Number of Objectives
# =========================
labels_obj = ["1 Objective", "2 Objectives", "3 Objectives", "4 Objectives"]
papers_obj = [1, 23, 16, 6]
colors_obj = ["#FFB347", "#77dd77", "#89CFF0", "#FF6961"]  # oranye, hijau, biru, merah

# =========================
# Data 2: Objective Types
# =========================
labels_types = [
    "Carbon emission", "Energy consumption", "Makespan", "Tardiness",
    "Schedule stability", "Machine workload", "Processing cost",
    "Quality", "Customer satisfaction", "Flowtime",
    "Idle time", "AGV working time"
]
papers_types = [2, 44, 37, 14, 8, 5, 2, 2, 2, 1, 1, 1]
colors_types = list(plt.cm.Pastel1.colors) + list(plt.cm.Pastel2.colors)

# =========================
# Figure & Subplots
# =========================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))

# -------------------------
# Subplot KIRI (Number of Objectives)
# -------------------------
total_obj = sum(papers_obj)
autopct_obj = lambda p: f"{p:.1f}%\n({int(round(p*total_obj/100.0))})"

wedges1, _, autotexts1 = ax1.pie(
    papers_obj,
    colors=colors_obj,
    autopct=autopct_obj,
    startangle=140,
    pctdistance=0.72,
    textprops={"fontsize": 20}
)

# Donut
centre1 = plt.Circle((0, 0), 0.60, fc="white")
ax1.add_artist(centre1)

for at in autotexts1:
    at.set_fontsize(20)
    at.set_fontweight("bold")
    at.set_color("black")

custom_positions_1 = {
    "1 Objective": (-1.1, 0.6),
    "2 Objectives": (-0.9, -0.8),
    "3 Objectives": (0.9, 0.8),
    "4 Objectives": (-0.8, 0.9),
}
for lbl, (x, y) in custom_positions_1.items():
    idx = labels_obj.index(lbl)
    ax1.text(x, y, lbl,
             ha="center", va="center",
             fontsize=20, fontweight="bold",
             color=darken(colors_obj[idx], 0.55))

ax1.text(0, 0, "Article Distribution\nby Number of Objectives",
         ha="center", va="center",
         fontsize=24, fontweight="bold", color="black")
ax1.axis("equal")

# -------------------------
# Subplot KANAN (Objective Types) — persentase out of 47
# -------------------------
total_types = sum(papers_types)

def fmt_types_out_of_47(p):
    # nilai slice berdasarkan total_types
    value = int(round(p * total_types / 100.0))
    if p < 3 or value == 0:
        return ""
    # persentase dihitung dari 46 (bukan dari total_types)
    ratio_percent = (value / 46) * 100
    return f"{ratio_percent:.0f}%\n({value})"

wedges2, texts2, autotexts2 = ax2.pie(
    papers_types,
    labels=labels_types,
    colors=colors_types,
    autopct=fmt_types_out_of_47,   # <<< gunakan formula out-of-47
    startangle=50,
    pctdistance=0.78,
    textprops={"fontsize": 20}
)

for t in texts2:
    t.set_fontweight("bold")

centre2 = plt.Circle((0, 0), 0.60, fc="white")
ax2.add_artist(centre2)

for at in autotexts2:
    at.set_fontsize(20)
    at.set_fontweight("bold")

manual_targets_2 = {
    "Carbon emission":        (1.00, 0.92),
    "AGV working time":       (1.10, 0.84),
    "Idle time":              (1.00, 0.76),
    "Flowtime":               (1.05, 0.68),
    "Customer satisfaction":  (1.35, 0.60),
    "Quality":                (1.13, 0.52),
    "Processing cost":        (1.34, 0.44),
}
name_to_index_2 = {name: i for i, name in enumerate(labels_types)}
for name in manual_targets_2:
    if name in name_to_index_2:
        texts2[name_to_index_2[name]].set_text("")  # hapus label otomatisnya
for name, (x, y) in manual_targets_2.items():
    ax2.text(x, y, name, ha="center", va="center",
             fontsize=20, color="black", fontweight="bold")

ax2.text(0, 0, "Distribution of\nObjective Types",
         ha="center", va="center", fontsize=24, fontweight="bold")

# Tambahkan teks keterangan di bawah judul
plt.text(0, -0.25, "Percentage is \ncalculated out of 46\n(total articles in cluster 1)",
         ha="center", va="center", fontsize=15, color="black", fontweight="bold")

ax2.axis("equal")

# -------------------------
# Layout & Simpan
# -------------------------
plt.tight_layout()
fig.savefig("fig combined two objective chart.pdf", format="pdf", bbox_inches="tight", pad_inches=0)
plt.show()
