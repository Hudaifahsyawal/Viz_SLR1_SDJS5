import matplotlib.pyplot as plt
import matplotlib as mpl

# ===== Data =====
labels = [
    "Carbon emission", "Energy consumption", "Makespan", "Tardiness",
    "Schedule stability", "Machine workload", "Processing cost",
    "Quality", "Customer satisfaction", "Flowtime",
    "Idle time", "AGV working time"
]
papers = [2, 44, 37, 14, 8, 5, 2, 2, 2, 1, 1, 1]

# (Opsional) pakai Calibri
mpl.rcParams["font.family"] = "Calibri"

# Warna pastel
colors = plt.cm.Pastel1.colors + plt.cm.Pastel2.colors

# Total & autopct (tampilkan hanya untuk irisan >= ~3%)
total = sum(papers)
def fmt(p):
    return f"{p:.1f}%\n({int(round(p*total/100.0))})" if p >= 3 else ""

# ===== Plot Donut =====
plt.figure(figsize=(10, 7))
wedges, texts, autotexts = plt.pie(
    papers,
    labels=labels,               # label nama kategori otomatis
    colors=colors,
    autopct=fmt,                 # persentase+jumlah (opsional)
    startangle=50,
    pctdistance=0.78,
    textprops={"fontsize": 20}
)

# Bold-kan semua label nama otomatis
for t in texts:
    t.set_fontweight("bold")

# Lingkaran putih (opsional, estetika)
centre_circle = plt.Circle((0, 0), 0.60, fc="white")
plt.gca().add_artist(centre_circle)

# Pertebal angka persentase
for at in autotexts:
    at.set_fontsize(20)
    at.set_fontweight("bold")

# ===== Nonaktifkan label otomatis untuk 3 kategori kecil, lalu tambahkan manual =====
manual_targets = {
    "Carbon emission": (1, 0.92),   # <-- ubah koordinat sesuai keinginan
    "AGV working time": ( 1.1, 0.84),
    "Idle time": ( 1, 0.76),
    "Flowtime": ( 1.05, 0.68),
    "Customer satisfaction": (1.35, 0.6),
    "Quality":    (1.13,  0.52),
    "Processing cost":       (1.34, 0.44),
}

# 1) kosongkan label otomatis di pinggir pie utk target
name_to_index = {name: i for i, name in enumerate(labels)}
for name in manual_targets:
    if name in name_to_index:
        texts[name_to_index[name]].set_text("")   # hapus label otomatisnya

# 2) tambahkan label manual di koordinat (x,y)
for name, (x, y) in manual_targets.items():
    plt.text(x, y, name, ha="center", va="center",
             fontsize=20, color="black",fontweight="bold")

# Teks tengah (opsional)
plt.text(0, 0, "Distribution of\nObjective Types",
         ha="center", va="center", fontsize=24, fontweight="bold")

# Layout rapi & borderless
plt.axis("equal")
plt.margins(0, 0)
plt.gcf().set_facecolor("white")
plt.tight_layout(pad=0)

# Simpan (opsional)
plt.savefig("fig Type of objectives.pdf", format="pdf", bbox_inches="tight", pad_inches=0)
plt.show()
