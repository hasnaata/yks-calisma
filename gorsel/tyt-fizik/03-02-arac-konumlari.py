import sys; sys.path.insert(0, "tools")
from cizim import *

# Eşit t aralıklarında konumlar. Hızlanan: 0, 1, 4, 9 birim (x, 3x, 5x). Yavaşlayan: 0, 5, 8, 9 birim (5x, 3x, x).
fig, axs = plt.subplots(2, 1, figsize=(6.2, 3.9))
satirlar = [
    ("Düzgün hızlanan", [0, 1, 4, 9], ["0", "v", "2v", "3v"], ["x", "3x", "5x"], MAVI),
    ("Düzgün yavaşlayan", [0, 5, 8, 9], ["3v", "2v", "v", "0"], ["5x", "3x", "x"], KIRMIZI),
]
for ax, (baslik, kon, hizlar, araliklar, renk) in zip(axs, satirlar):
    ax.set_xlim(-0.9, 10.2); ax.set_ylim(-1.5, 1.7); ax.axis("off")
    ax.plot([-0.6, 9.8], [0, 0], color=CIZGI, lw=3, solid_capstyle="round")
    for i, (k, h) in enumerate(zip(kon, hizlar)):
        ax.add_patch(patches.FancyBboxPatch((k - 0.32, 0.12), 0.64, 0.34, boxstyle="round,pad=0.03", color=renk))
        ax.text(k, 0.75, h, ha="center", va="bottom", color=renk, fontsize=12)
        ax.plot([k, k], [-0.12, 0.08], color=SOLUK, lw=1.2)
        ax.text(k, -0.25, ["0", "t", "2t", "3t"][i], ha="center", va="top", color=SOLUK, fontsize=11)
    for a, b, et in zip(kon[:-1], kon[1:], araliklar):
        ax.annotate("", xy=(b, -0.95), xytext=(a, -0.95), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1))
        ax.text((a + b) / 2, -1.05, et, ha="center", va="top", color=YAZI, fontsize=12)
    ax.text(-0.8, 1.45, baslik, ha="left", va="center", color=renk, fontsize=12, fontweight="bold")
    ax.text(9.95, 0.75, "hız", ha="left", va="bottom", color=SOLUK, fontsize=10)
    ax.text(9.95, -0.25, "zaman", ha="left", va="top", color=SOLUK, fontsize=10)
fig.tight_layout(h_pad=0.4)
kaydet(fig, __file__)
