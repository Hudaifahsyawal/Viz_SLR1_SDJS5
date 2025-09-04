import matplotlib.pyplot as plt
import pandas as pd

# ===== Data =====
data = {
    "nash equilibrium": {"_total": 1, "_subs": {}},
    "vector reward": {"_total": 1, "_subs": {}},
    "constrain based": {"_total": 2, "_subs": {
        "lexicographic programming": 1,
        "e-constraint": 1
    }},
    "scalarize": {"_total": 9, "_subs": {
        "normalized weighted sum": 5,
        "sum": 2,
        "weighted sum": 2
    }},
    "Pareto front": {"_total": 32, "_subs": {
        "pareto front - ND": 27,
        "pareto front + weighted sum": 3,
        "TOPSIS": 2
    }},
}

# ===== Alias/normalisasi label agar cocok dengan legend yang diinginkan =====
# (user minta "pareto front + ND", data sumber pakai "pareto front - ND")
sub_alias = {
    "pareto front - ND": "pareto front + ND",
    # lainnya dibiarkan sama
}

# ===== Siapkan DataFrame stacked =====
approaches = list(data.keys())

# Kumpulkan semua sub-approach (dengan alias)
all_subs = set()
for info in data.values():
    for sub in info["_subs"].keys():
        all_subs.add(sub_alias.get(sub, sub))

# Tambahkan kolom dummy untuk approach tanpa sub (pakai nama approach sebagai label legend)
for main, info in data.items():
    if not info["_subs"]:
        all_subs.add(main)

# Buat DF nol
df = pd.DataFrame(0, index=approaches, columns=sorted(all_subs))

plt.rcParams["font.family"] = "Calibri"

# Isi nilai
for main, info in data.items():
    if info["_subs"]:
        for sub, v in info["_subs"].items():
            df.loc[main, sub_alias.get(sub, sub)] = v
    else:
        # isikan total di kolom bernama persis seperti nama approach (untuk legend)
        df.loc[main, main] = info["_total"]

# ===== Plot horizontal stacked bar =====
ax = df.plot(
    kind="barh",
    stacked=True,
    figsize=(10, 7),
    colormap="Set3"
)

# Label nilai di dalam tiap segmen bar (skip jika 0)
for container in ax.containers:
    labels = [f"{patch.get_width():.0f}" if patch.get_width() > 0 else ""
              for patch in container]
    ax.bar_label(container, labels=labels, label_type="center", fontsize=18)

# ===== Tambahkan label total HANYA untuk 3 approach tertentu =====
targets = ["Pareto front", "scalarize", "constrain based"]
totals = df.sum(axis=1)
idx = list(df.index)  # urutan bar pada sumbu Y

for name in targets:
    if name in totals.index:
        i = idx.index(name)          # posisi Y bar
        total = int(totals.loc[name])
        ax.text(total + 0.5, i, str(total),
                va="center", ha="left",
                fontsize=18, fontweight="bold", color="black")

# ===== Legend: urutkan sesuai permintaan =====
custom_order = [
    "TOPSIS",
    "pareto front + ND",
    "pareto front + weighted sum",
    "normalized weighted sum",
    "sum",
    "weighted sum",
    "e-constraint",
    "lexicographic programming",
    "vector reward",
    "nash equilibrium"
]

handles, labels = ax.get_legend_handles_labels()
handle_map = dict(zip(labels, handles))
ordered_handles = [handle_map[lbl] for lbl in custom_order if lbl in handle_map]
ordered_labels  = [lbl for lbl in custom_order if lbl in handle_map]

ax.legend(
    ordered_handles, ordered_labels,
    title="Sub-approach",
    fontsize=18,
    title_fontsize=18,
    loc="lower right",
    bbox_to_anchor=(1, 0),   # kanan-bawah
    frameon=True
)

ax = plt.gca()
ax.spines["top"].set_visible(False)     # Hilangkan border atas
ax.spines["right"].set_visible(False)

# ===== Styling =====
plt.title("Multi-Objectives Approaches", fontsize=24, fontweight="bold")
plt.xlabel("Number of papers", fontsize=18, fontweight="bold")
plt.ylabel("Approach", fontsize=18, fontweight="bold")
plt.xticks(fontsize=16)
plt.yticks(fontsize=18)

plt.tight_layout()
plt.savefig("fig MO approaches.pdf", format="pdf", bbox_inches="tight", pad_inches=0)
plt.show()
