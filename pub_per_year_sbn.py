import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import MultipleLocator

# ====== Data ======
data = {
    "years": [2020, 2021, 2022, 2023, 2024, 2025],
    "Env": [5, 4, 4, 6, 15, 14],
    "HF": [0, 2, 1, 4, 2, 3],
    "Env + HF": [0, 0, 0, 1, 3, 1],
    "TOTAL": [5, 6, 5, 11, 20, 18]
}
df = pd.DataFrame(data)

# ====== Set seaborn style ======
sns.set_theme(style="whitegrid", font="Calibri")

# ====== Plot ======
x = np.arange(len(df["years"]))
plt.figure(figsize=(10, 6))

# Area charts dengan seaborn pastel colors (alpha 0.75)
plt.fill_between(x, df["Env"], color=sns.color_palette("pastel")[1], alpha=0.75, label="Env")
plt.fill_between(x, df["HF"], color=sns.color_palette("pastel")[2], alpha=0.75, label="HF")
plt.fill_between(x, df["Env + HF"], color=sns.color_palette("pastel")[3], alpha=0.75, label="Env + HF")

# Line plot TOTAL dengan seaborn lineplot
sns.lineplot(x=x, y=df["TOTAL"], color="black", marker="o", linestyle="--", linewidth=2, label="TOTAL")

# Tambahkan label pada TOTAL
for i, total in enumerate(df["TOTAL"]):
    plt.text(x[i], total + 0.5, str(total), ha="center", va="bottom", fontsize=10, fontweight="bold")

# Tata letak & label
plt.title("Env, HF, Env + HF (Area) dan TOTAL (Line) per Tahun", fontsize=14, fontweight="bold")
plt.xlabel("Tahun", fontsize=12)
plt.ylabel("Jumlah", fontsize=12)
plt.xticks(x, df["years"])

# Grid y-axis tiap kelipatan 3
plt.gca().yaxis.set_major_locator(MultipleLocator(3))
plt.grid(True, axis="y", linestyle="--", alpha=0.6)

plt.legend()
plt.tight_layout()
plt.show()
