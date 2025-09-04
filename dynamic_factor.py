import matplotlib.pyplot as plt
import matplotlib as mpl

# ===== Data =====
factors = [
    "Job Arrival",
    "Machine Breakdown",
    "Processing Time",
    "Rework & Inspection",
    "Job Cancellation",
    "Tools Degradation",
    "change in Job Priority",
    "Due Date Change",
    "Operator Unavailability"
]
articles = [26, 26, 9, 6, 3, 3, 2, 1, 1]

# (Opsional) pakai Calibri
mpl.rcParams["font.family"] = "Calibri"

# Warna pastel
colors = plt.cm.Pastel1.colors + plt.cm.Pastel2.colors

# ===== Custom autopct =====
def fmt(pct, allvalues):
    total = sum(allvalues)
    value = int(round(pct * total / 100.0))
    if value == 0:
        return ""
    # hitung persen berdasarkan pembagi 47
    ratio_percent = (value / 47) * 100
    # tampilkan hanya jika lebih dari 5%
    if ratio_percent > 5:
        return f"{ratio_percent:.0f}% ({value})"
    else:
        return ""

# ===== Plot Donut =====
plt.figure(figsize=(10, 7))
wedges, texts, autotexts = plt.pie(
    articles,
    labels=factors,
    colors=colors,
    autopct=lambda pct: fmt(pct, articles),  # gunakan custom formula
    startangle=50,
    pctdistance=0.75,
    textprops={"fontsize": 20}
)

# Lingkaran putih (membuat pie jadi donut)
centre_circle = plt.Circle((0, 0), 0.60, fc="white")
plt.gca().add_artist(centre_circle)

# Styling label formula
for at in autotexts:
    at.set_fontsize(20)
    at.set_fontweight("bold")

# Bold untuk label kategori
for t in texts:
    t.set_fontweight("bold")
    t.set_fontsize(20)

# Tambahkan teks di tengah
plt.text(0, 0, "Dynamic Factors", ha="center", va="center",
         fontsize=24, fontweight="bold", color="black")

# Tambahkan teks keterangan di bawah judul
plt.text(0, -0.2, "Percentage is \ncalculated out of 46\n(total articles in cluster 1)",
         ha="center", va="center", fontsize=15, color="black", fontweight="bold")

# Layout
plt.axis("equal")
plt.margins(0, 0)
plt.gcf().set_facecolor("white")
plt.tight_layout(pad=0)

# Simpan (opsional)
plt.savefig("fig dynamic factors.pdf", format="pdf", bbox_inches="tight", pad_inches=0)
plt.show()
