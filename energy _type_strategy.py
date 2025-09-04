import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

# (Opsional) gunakan font Calibri
mpl.rcParams["font.family"] = "Calibri"

# ===== Data 1 (kiri) =====
labels_energy = [
    "Processing", "Idle / Standby", "Warm-up / Start ",
    "Auxiliary", "Tool \nChange", "Transport \nwith Load",
    "Transport Non Load", "Peak and Off period", "Maintenance"
]
papers_energy = [42, 33, 12, 5, 5, 13, 2, 1, 1]

# ===== Data 2 (kanan) =====
labels_strategy = [
    "Speed Level",
    "On Off / \nPower Saving \nMode",
    "Time of Use \nEnergy",
    "Technological Mix",
    "Energy Cost"
]
papers_strategy = [12, 7, 1, 42, 1]

# ===== Fungsi umum Donut Chart (dengan dukungan label manual) =====
def plot_donut(
    ax, labels, values, title, *,
    min_pct=3, startangle=50, label_fontsize=20,
    wedge_width=0.4,
    manual_positions=None,         # dict: {label: (x, y)}
    show_leader=True               # tampilkan garis penunjuk ke label manual
):
    """
    Persentase label ditampilkan sebagai (value/46)*100.
    'min_pct' tetap mengacu pada porsi slice terhadap total pie (untuk menghindari label menumpuk).
    """
    total = sum(values)
    colors = list(plt.cm.Pastel1.colors) + list(plt.cm.Pastel2.colors)

    def fmt(p):
        # p = persentase slice terhadap total pie (0..100)
        value = int(round(p * total / 100.0))
        if p < min_pct or value == 0:
            return ""
        ratio_percent = (value / 46) * 100.0
        return f"{ratio_percent:.0f}%\n({value})"

    wedges, texts, autotexts = ax.pie(
        values,
        labels=labels,
        colors=colors[:len(labels)],
        autopct=fmt,                 # <<— pakai out-of-46
        startangle=startangle,
        pctdistance=0.75,
        textprops={"fontsize": label_fontsize}
    )

    # Donut (lingkaran putih)
    centre_circle = plt.Circle((0, 0), 1 - wedge_width, fc="white")
    ax.add_artist(centre_circle)

    # Styling angka persentase/jumlah
    for at in autotexts:
        at.set_fontsize(20)
        at.set_fontweight("bold")

    # ===== Tangani label manual (jika ada) =====
    if manual_positions:
        name_to_idx = {name: i for i, name in enumerate(labels)}
        for name, (mx, my) in manual_positions.items():
            if name in name_to_idx:
                idx = name_to_idx[name]
                # 1) kosongkan label otomatis di tepi pie
                texts[idx].set_text("")
                # 2) tambahkan label manual
                ax.text(mx, my, name, ha="center", va="center",
                        fontsize=label_fontsize, color="black")

                # 3) garis penunjuk (opsional) dari wedge ke label manual
                if show_leader:
                    w = wedges[idx]
                    theta_mid = np.deg2rad((w.theta1 + w.theta2) / 2.0)
                    r = 0.85  # radius asal leader line (sedikit di luar donut)
                    x0, y0 = r * np.cos(theta_mid), r * np.sin(theta_mid)
                    ax.annotate("",
                                xy=(mx, my), xytext=(x0, y0),
                                arrowprops=dict(arrowstyle="-", lw=1.2, color="black"))

    # Title + keterangan di tengah donut
    ax.text(0, 0.12, title, ha="center", va="center",
            fontsize=24, fontweight="bold")
    ax.text(0, -0.18, "Percentage is \ncalculated out of 46\n(total articles in cluster 1)",
            ha="center", va="center", fontsize=15, color="black", fontweight="bold")

    ax.axis("equal")
    return wedges, texts, autotexts


# ===== Plot 1×2 =====
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7), gridspec_kw={'width_ratios': [1, 1]})

# --- Donut kiri: Type of Energy ---
manual_positions_energy = {
    "Maintenance": (0.8, 0.96),
    "Peak and Off period": (1.0, 0.88),
    "Transport Non Load": (1.05, 0.80),
}
plot_donut(
    ax1, labels_energy, papers_energy, "Type of Energy",
    startangle=60, label_fontsize=24,
    manual_positions=manual_positions_energy, show_leader=False
)

# --- Donut kanan: Efficiency Strategy (diputar 250°) ---
plot_donut(
    ax2, labels_strategy, papers_strategy, "Efficiency Strategy",
    startangle=250, label_fontsize=24,
    manual_positions=None, show_leader=False
)
# plt.margins(0, 0)
plt.tight_layout()
plt.savefig("fig energy type and strategy.pdf", format="pdf", bbox_inches="tight", pad_inches=0)
plt.show()
