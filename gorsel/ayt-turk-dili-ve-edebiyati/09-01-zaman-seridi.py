import sys; sys.path.insert(0, "tools")
from cizim import *

# Servetifünun zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.4, 2.0)
ax.set_xlim(1884, 1915); ax.set_ylim(-2.5, 0.9); ax.axis("off")
ax.add_patch(patches.Rectangle((1886, -0.06), 1896 - 1886, 0.12, color=CIZGI, lw=0))
ax.add_patch(patches.Rectangle((1896, -0.12), 1901 - 1896, 0.24, color=MAVI, lw=0))
ax.add_patch(patches.Rectangle((1901, -0.06), 1909 - 1901, 0.12, color=CIZGI, lw=0))
ax.add_patch(patches.Rectangle((1909, -0.12), 1912 - 1909, 0.24, color=SARI, lw=0))
ax.text(1890.5, 0.35, "Tanzimat II", ha="center", va="bottom", fontsize=10, color=SOLUK)
ax.text(1898.5, 0.35, "Servetifünun", ha="center", va="bottom", fontsize=10, color=MAVI)
ax.text(1910.5, 0.35, "Fecriati", ha="center", va="bottom", fontsize=10, color=SARI)
olaylar = [(1896, "topluluk\noluşur"),
           (1901, "dergi\nkapatılır"), (1909, "Fecriati\nkurulur")]
for yil, ad in olaylar:
    ax.plot([yil, yil], [0, -0.95], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    ax.text(yil, -1.0, str(yil), ha="center", va="top", fontsize=12, fontweight="bold")
    ax.text(yil, -1.45, ad, ha="center", va="top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
