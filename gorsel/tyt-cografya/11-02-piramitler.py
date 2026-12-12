import sys; sys.path.insert(0, "tools")
from cizim import *

# Beş nüfus piramidi tipinin şematik görünümü. Değerler temsilîdir (her yaş grubunun toplam nüfustaki yüzdesi, cinsiyet başına).
tipler = [
    ("Kenarları içe çökük", [17, 12, 8.5, 5.5, 3.5, 2, 1, 0.4, 0.1]),
    ("Düzgün üçgen", [14, 12, 10, 8, 6, 4.5, 3, 1.6, 0.6]),
    ("Asimetrik", [8, 10, 11, 9, 6, 3.5, 2, 0.8, 0.2]),
    ("Arı kovanı", [5.5, 6, 6.5, 7, 7, 6.5, 5.5, 4, 2]),
    ("Çan", [7, 6, 4.5, 6.5, 7, 6.5, 5, 3.5, 1.5]),
]
fig, eks = plt.subplots(2, 3, figsize=(6.5, 5.2))
eks = eks.ravel()
y = np.arange(9)
for ax, (ad, v) in zip(eks, tipler):
    v = np.array(v)
    ax.barh(y, -v, height=0.92, color=MAVI_ACIK, edgecolor=MAVI, lw=0.8)
    ax.barh(y, v, height=0.92, color=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=0.8)
    ax.set_xlim(-18, 18); ax.set_ylim(-0.7, 8.7); ax.axis("off")
    ax.set_title(ad, fontsize=11, color=YAZI)
son = eks[5]; son.axis("off"); son.set_xlim(-18, 18); son.set_ylim(-0.7, 8.7)
son.barh(6, -9, height=1.4, color=MAVI_ACIK, edgecolor=MAVI, lw=0.8)
son.barh(6, 9, height=1.4, color=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=0.8)
son.text(-4.5, 4.4, "Erkek", ha="center", fontsize=11, color=MAVI)
son.text(4.5, 4.4, "Kadın", ha="center", fontsize=11, color=KIRMIZI)
son.annotate("", xy=(-15, 8.3), xytext=(-15, 1.0), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.2))
son.text(-13, 1.3, "Alt: 0-9 yaş\nÜst: 80 ve üzeri", ha="left", va="bottom", fontsize=10, color=SOLUK)
fig.tight_layout()
kaydet(fig, __file__)
