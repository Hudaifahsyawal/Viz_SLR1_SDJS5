import matplotlib.pyplot as plt
import pandas as pd

# ====== Data ======
data = {
    "Problem Type": [
        "job shop",
        "parallel machine",
        "flexible job shop",
        "hybrid flow shop",
        "distributed flexible job shop",
        "distributed hybrid flowshop",
        "distributed flexible flowshop"
    ],
    "Count": [5, 3, 26, 5, 5, 1, 1]
}
df = pd.DataFrame(data)

# ====== Set font ke Calibri ======
plt.rcParams["font.family"] = "Calibri"

# ====== Custom order (atas → bawah) ======
custom_order = [
    "flexible job shop",
    "job shop",
    "distributed flexible job shop",
    "hybrid flow shop",
    "parallel machine",
    "distributed flexible flowshop",
    "distributed hybrid flowshop"
]
df["Problem Type"] = pd.Categorical(df["Problem Type"], categories=custom_order, ordered=True)
df = df.sort_values("Problem Type")

# ====== Palet pastel per grup ======
color_group_A = "#77dd77"  # teal/mint pastel
color_group_B = "#FFB347"  # peach pastel
color_group_C = "#C7CEEA"  # lavender pastel

color_map = {
    "flexible job shop": color_group_A,
    "job shop": color_group_A,
    "distributed flexible job shop": color_group_A,
    "hybrid flow shop": color_group_B,
    "distributed flexible flowshop": color_group_B,
    "distributed hybrid flowshop": color_group_B,
    "parallel machine": color_group_C,
}

bar_colors = df["Problem Type"].map(color_map)

# ====== Plot (dibalik urutannya supaya flexible job shop di atas) ======
plt.figure(figsize=(10, 7))
bars = plt.barh(df["Problem Type"][::-1], df["Count"][::-1],
                color=bar_colors[::-1], edgecolor="white")

# Label angka di ujung bar
for bar in bars:
    w = bar.get_width()
    plt.text(w + 0.3, bar.get_y() + bar.get_height()/2, str(int(w)),
             va="center", ha="left", fontsize=18, fontweight="bold")

# Styling
plt.title("Distribution of Workshop Layout", fontsize=24, fontweight="bold")
plt.xlabel("Number of Articles", fontsize=16, fontweight="bold")
# plt.ylabel("Problem Type", fontsize=16, fontweight="bold")
plt.xticks(fontsize=16)
plt.yticks(fontsize=18)

ax = plt.gca()
ax.xaxis.grid(False) #True, linestyle="--", alpha=0.6)
ax.yaxis.grid(False)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("fig workshop Layout.pdf", format="pdf", bbox_inches="tight")
plt.show()
