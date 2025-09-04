import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib import colors as mcolors

# Fungsi untuk membuat warna lebih gelap
def darken(hex_color, factor=0.6):
    r, g, b = mcolors.to_rgb(hex_color)
    return (r*factor, g*factor, b*factor)

# ===== Data =====
labels = ["1 Objective", "2 Objectives", "3 Objectives", "4 Objectives"]
papers = [1, 23, 16, 6]
colors = ["#FFB347", "#77dd77", "#89CFF0", "#FF6961"]

# (Opsional) gunakan font Calibri jika tersedia di sistem Anda
import matplotlib as mpl
mpl.rcParams["font.family"] = "Calibri"

# Hitung total
total = sum(papers)
autopct = lambda p: f"{p:.1f}%\n({int(round(p*total/100.0))})"

# ===== Plot Donut =====
plt.figure(figsize=(9, 7))
wedges, _, autotexts = plt.pie(
    papers,
    colors=colors,
    autopct=autopct,
    startangle=140,
    pctdistance=0.72,
    textprops={"fontsize": 20}
)

# Lingkaran putih di tengah
centre_circle = plt.Circle((0, 0), 0.60, fc="white")
plt.gcf().gca().add_artist(centre_circle)

# Styling persentase & jumlah
for autotext in autotexts:
    autotext.set_fontsize(20)
    autotext.set_fontweight("bold")
    autotext.set_color("black")

# ===== Custom posisi labels =====
# Anda bebas mengatur (x,y) sesuai layout yang diinginkan
custom_positions = {
    "1 Objective": (-1.1, 0.6),
    "2 Objectives": (-0.9, -0.8),
    "3 Objectives": (0.9, 0.8),
    "4 Objectives": (-0.8, 0.9),
}

for lbl, (x, y) in custom_positions.items():
    idx = labels.index(lbl)
    label_color = darken(colors[idx], 0.55)  # lebih gelap
    plt.text(x, y, lbl,
             ha="center", va="center",
             fontsize=20, fontweight="bold",
             color=label_color)

# Tambahkan total di tengah bawah
plt.text(0, 0, f"Article Distribution \nby Number of Objectives",
         ha="center", va="center",
         fontsize=24, fontweight="bold", color="black")

# Judul
# plt.title("Distribution of Papers by Number of Objectives",
#           fontsize=15, fontweight="bold")


# ===== Hapus title dan margin =====
plt.axis("equal")     # pastikan bulat
# plt.margins(0, 0)     # hilangkan margin
plt.gcf().set_facecolor("white")
plt.tight_layout(pad=0)

# Simpan borderless (opsional)
plt.savefig("fig number of objectives.pdf", format="pdf", bbox_inches="tight", pad_inches=0)

plt.show()
