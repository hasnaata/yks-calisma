import sys; sys.path.insert(0, "tools")
from cizim import *

# Toplumcu şiirin kilometre taşları (ölçekli zaman şeridi, tarihler MEBİ özetinden)
fig, ax = sekil(6.4, 3.3)
ax.set_xlim(1922, 1962); ax.set_ylim(-2.8, 2.8); ax.axis("off")
ax.add_patch(patches.Rectangle((1923, -0.12), 1940 - 1923, 0.24, color=KIRMIZI, lw=0))
ax.add_patch(patches.Rectangle((1940, -0.12), 1960 - 1940, 0.24, color=SARI, lw=0))
ax.text(1935, -0.35, "1923–1940\n1. kuşak", ha="center", va="top", fontsize=10, color=KIRMIZI)
ax.text(1944.5, -0.35, "1940–1960\n2. kuşak", ha="center", va="top", fontsize=10, color=SARI)
olaylar = [(1928, "Güneşi İçenlerin\nTürküsü (Bakü)", 1), (1929, "835 Satır\n(Türkiye)", -1),
           (1943, "Rıfat Ilgaz\nYarenlik", 1), (1952, "Mavi dergisi\n1952–1956", -1)]
for yil, ad, yon in olaylar:
    ax.plot([yil, yil], [0, 0.9 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    ax.text(yil, 1.0 * yon, str(yil), ha="center", va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(yil, 1.5 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
