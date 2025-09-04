import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams["font.family"] = "Calibri"

# ===== Data =====
number_dynamic_factors = {
    "One Factor": 21,
    "Two Factors": 19,
    "Three Factors": 6,
}

scheduling_approaches = {
    "completely reactive": 13,
    "Robust Proactive": 0,
    "predictive reactive": 24,
    "proactive reactive": 10
}

rescheduling_time = {
    "Periodic Interval": 2,
    "event driven": 33,
    "Hybrid": 2
}

rescheduling_strategies = {
    "partial reschedule": 23,
    "completely reschedule": 16,
    "inverse schedule": 2,
    "robust repair": 10
}

datasets = [
    ("[a] Number of Dynamic Factors", number_dynamic_factors),
    ("[b] Scheduling Approaches", scheduling_approaches),
    ("[c] Rescheduling Time", rescheduling_time),
    ("[d] Rescheduling Strategies", rescheduling_strategies)
]

# ===== Plot Subplots (2x2) =====
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
axes = axes.flatten()

for ax, (title, data) in zip(axes, datasets):
    labels = list(data.keys())
    values = list(data.values())

    # Buat bar chart
    ax.barh(labels, values, color=plt.cm.Pastel2.colors)

    # Tambahkan label angka di ujung bar
    for i, v in enumerate(values):
        ax.text(v + 0.5, i, str(v), va="center", fontsize=16, fontweight="bold")

    ax.set_title(title, fontsize=20, fontweight="bold")

    # Atur label sumbu X dan Y dengan fontsize
    ax.set_xlabel("Number of Articles", fontsize=14)
    # ax.set_ylabel("Category", fontsize=14, fontweight="bold")

    # Atur ukuran font ticks di axis X dan Y
    ax.tick_params(axis="x", labelsize=16)
    ax.tick_params(axis="y", labelsize=16)

    # Range sumbu X
    ax.set_xlim(0, max(values) + 5)

    # Hilangkan garis atas & kanan
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.subplots_adjust(hspace=0.35)
plt.savefig("fig DYnamic aspect full.pdf", format="pdf", bbox_inches="tight", pad_inches=0)
plt.show()
