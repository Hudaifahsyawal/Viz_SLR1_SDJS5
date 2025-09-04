import matplotlib.pyplot as plt
import matplotlib as mpl

# ===== Data =====
labels = [
    "Meta Heuristic",
    "Reinforcement Learning",
    "Hyper Heuristic",
    "Heuristic",
    "Machine Learning",
    "Game Theory",
    "Hybrid"
]
papers = [31, 12, 7, 5, 5, 1, 12]

# (Opsional) pakai Calibri
mpl.rcParams["font.family"] = "Calibri"

# Warna default (tab10)
colors = plt.cm.Pastel1.colors

# Hitung total untuk format persentase
total = sum(papers)
def fmt(p):
    n = int(round(p*total/100.0))
    return f"{p:.1f}%\n({n})" if p > 3 else ""   # tampilkan hanya jika >3%

# ===== Plot Donut =====
plt.figure(figsize=(10, 7))
wedges, texts, autotexts = plt.pie(
    papers,
    labels=labels,
    colors=colors,
    autopct=fmt,
    startangle=50,
    pctdistance=0.75,
    textprops={"fontsize": 20},   # font size label kategori
)

# Lingkaran putih → jadi donut
centre_circle = plt.Circle((0, 0), 0.60, fc="white")
plt.gca().add_artist(centre_circle)

# Styling angka persentase
for at in autotexts:
    at.set_fontsize(20)
    at.set_fontweight("bold")

# Judul di tengah donut
plt.text(0, 0, "Scheduling\nTechniques",
         ha="center", va="center",
         fontsize=24, fontweight="bold")

# Layout bersih
plt.axis("equal")
plt.tight_layout()

# Simpan (opsional)
# plt.savefig("scheduling_techniques_donut.pdf", format="pdf", bbox_inches="tight", pad_inches=0)

plt.show()
