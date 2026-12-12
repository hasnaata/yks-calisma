import sys; sys.path.insert(0, "tools")
from cizim import *

# Millî Edebiyat yılları ve hikâyelere konu olan savaşlar (ölçekli zaman şeridi)
fig, ax = sekil(6.4, 2.8)
ax.set_xlim(1909.5, 1924.5); ax.set_ylim(-2.6, 2.2); ax.axis("off")
ax.add_patch(patches.Rectangle((1911, -0.12), 12, 0.24, color=YESIL, lw=0))
ax.text(1917, -0.35, "Millî Edebiyat", ha="center", va="top", fontsize=11, color=YESIL, fontweight="bold")
savaslar = [(1912, 1913, KIRMIZI, "Balkan\nSavaşları"), (1914, 1918, SARI, "Birinci Dünya\nSavaşı"),
            (1919, 1922, MAVI, "Millî\nMücadele")]
for a, b, renk, ad in savaslar:
    ax.add_patch(patches.Rectangle((a, 0.45), b - a, 0.3, color=renk, lw=0))
    ax.text((a + b) / 2, 0.9, ad, ha="center", va="bottom", fontsize=9.5, color=renk)
for yil, ad in ((1911, "Yeni Lisan"), (1923, "Cumhuriyet")):
    ax.plot([yil, yil], [-0.12, -1.35], color=CIZGI, lw=1, zorder=0)
    ax.text(yil, -1.4, str(yil), ha="center", va="top", fontsize=10.5, fontweight="bold")
    ax.text(yil, -2.0, ad, ha="center", va="top", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
