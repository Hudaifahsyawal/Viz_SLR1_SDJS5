import matplotlib.pyplot as plt
import matplotlib as mpl

# ===== Data =====
approaches = [
    "completely reactive",
    "Robust Proactive",
    "predictive reactive",
    "proactive reactive"
]
articles = [13, 0, 24, 10]

# Hapus kategori dengan 0 artikel
approaches = [a for a, v in zip(approaches, articles) if v > 0]
articles  = [v for v in articles if v > 0]

# (Opsional) pakai Calibri
mpl.rcParams["font.family"] = "Calibri"

# Warna pastel
colors = plt.cm.Pastel1.colors

# Total & fungsi autopct
total = sum(articles)
def fmt(p):
    value = int(round(p*total/100.0))
    return f"{p:.1f}%\n({value})" if p > 3 else ""

# ===== Plot Donut =====
plt.figure(figsize=(8, 6))
wedges, texts, autotexts = plt.pie(
    articles,
    labels=approaches,
    colors=colors,
    autopct=fmt,
    startangle=50,
    pctdistance=0.75,
    textprops={"fontsize": 12},
    wedgeprops={"width": 0.35}
)

# Lingkaran putih (donut)
centre_circle = plt.Circle((0, 0), 0.60, fc="white")
plt.gca().add_artist(centre_circle)

# Styling label persentase
for at in autotexts:
    at.set_fontsize(12)
    at.set_fontweight("bold")

# Bold untuk label kategori
for t in texts:
    t.set_fontweight("bold")
    t.set_fontsize(12)

# Tambahkan teks di tengah
plt.text(0, 0, "Scheduling Approaches", ha="center", va="center",
         fontsize=16, fontweight="bold", color="black")

# Layout
plt.axis("equal")
plt.margins(0, 0)
plt.gcf().set_facecolor("white")
plt.tight_layout(pad=0)

# Simpan (opsional)
# plt.savefig("scheduling_approaches_donut.pdf", format="pdf", bbox_inches="tight", pad_inches=0)

plt.show()
