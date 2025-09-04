import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

# ====== Data ======
data = {
    "years": [2020, 2021, 2022, 2023, 2024, 2025],
    "Env": [5, 5, 3, 6, 15, 12],
    "HF": [0, 2, 2, 2, 2, 3],
    "Env + HF": [0, 0, 0, 1, 3, 1],
    "TOTAL": [5, 6, 5, 11, 19, 17]
}
df = pd.DataFrame(data)

# ====== Set font ke Calibri ======
plt.rcParams["font.family"] = "Calibri"

# ====== Plot ======
x = np.arange(len(df["years"]))
plt.figure(figsize=(10, 7))

# Area charts dengan 75% transparansi
plt.fill_between(x, df["Env"], color="#FFB347", alpha=0.75, label="Env")        # pastel orange
plt.fill_between(x, df["HF"], color="#77dd77", alpha=0.75, label="HF")          # pastel green
plt.fill_between(x, df["Env + HF"], color="#FF6961", alpha=0.75, label="Env + HF") # pastel red

# Line plot untuk TOTAL
plt.plot(x, df["TOTAL"], marker="o", linestyle="--", linewidth=2, color="black", label="TOTAL")

# ====== Tambahkan label untuk setiap kategori ======
# Env
for i, val in enumerate(df["Env"]):
    if val > 0:
        plt.text(x[i], val - 1, str(val), ha="center", va="bottom", fontsize=18, color="#8B4513")  # lebih gelap dari orange

# HF
for i, val in enumerate(df["HF"]):
    if val > 0:
        plt.text(x[i], val - 1, str(val), ha="center", va="bottom", fontsize=18, color="#006400")  # hijau lebih gelap

# Env + HF
for i, val in enumerate(df["Env + HF"]):
    if val > 0:
        plt.text(x[i], val - 1, str(val), ha="center", va="bottom", fontsize=18, color="#8B0000")  # merah lebih gelap

# TOTAL
for i, total in enumerate(df["TOTAL"]):
    plt.text(x[i], total + 0.5, str(total), ha="center", va="bottom", fontsize=18)
# Tata letak & label
plt.title("Number of Yearly Publication", fontsize=24, fontweight="bold")
plt.xlabel("Year", fontsize=18)
plt.ylabel("Number of Paper", fontsize=18)
plt.xticks(x, df["years"], fontsize=18)
plt.yticks(fontsize=18)

# Grid y-axis tiap kelipatan 3
plt.gca().yaxis.set_major_locator(MultipleLocator(3))
plt.grid(True, axis="y", linestyle="--", alpha=0.6)

ax = plt.gca()
ax.spines["top"].set_visible(False)     # Hilangkan border atas
ax.spines["right"].set_visible(False)

plt.legend(fontsize=18)
plt.tight_layout()
plt.savefig("fig Publication_perYear.pdf", format="pdf", bbox_inches="tight")
plt.show()
