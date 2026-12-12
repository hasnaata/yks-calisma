import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'de yerel rüzgâr adları ve estikleri yön. Kırmızı: sıcak, mavi: soğuk, gri: tabloda yok.
ruzgarlar = [  # (yön açısı: kuzey 90, ad, yön, renk)
    (90, "Yıldız", "K", MAVI), (45, "Poyraz", "KD", MAVI), (0, "Gündoğusu", "D", SOLUK),
    (-45, "Keşişleme", "GD", KIRMIZI), (-90, "Kıble", "G", KIRMIZI), (-135, "Lodos", "GB", KIRMIZI),
    (180, "Günbatısı", "B", SOLUK), (135, "Karayel", "KB", MAVI),
]
fig, ax = sekil(5.6, 5.0)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2.1, 2.1); ax.set_ylim(-1.85, 1.85)
ax.add_patch(patches.Circle((0, 0), 0.22, fc=SARI_ACIK, ec=SARI, lw=1.4, zorder=3))
for aci_, ad, yon, renk in ruzgarlar:
    r = np.radians(aci_); x, y = np.cos(r), np.sin(r)
    ax.annotate("", xy=(0.3 * x, 0.3 * y), xytext=(1.15 * x, 1.15 * y),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.4, mutation_scale=18))
    ax.text(1.42 * x, 1.42 * y, f"{ad}\n({yon})", color=renk, fontsize=13, ha="center", va="center",
            weight="bold" if renk != SOLUK else "normal")
kaydet(fig, __file__)
