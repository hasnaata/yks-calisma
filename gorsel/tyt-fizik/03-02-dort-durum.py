import sys; sys.path.insert(0, "tools")
from cizim import *

# Dört durumun hız-zaman grafikleri ve ivme işaretleri.
fig, axs = plt.subplots(2, 2, figsize=(6.2, 4.6))
durumlar = [
    ("+x yönünde hızlanan", [1, 3], "a > 0", MAVI),
    ("−x yönünde hızlanan", [-1, -3], "a < 0", MAVI),
    ("+x yönünde yavaşlayan", [3, 0.6], "a < 0", KIRMIZI),
    ("−x yönünde yavaşlayan", [-3, -0.6], "a > 0", KIRMIZI),
]
for ax, (bas, v, a, renk) in zip(axs.flat, durumlar):
    for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
    ax.axhline(0, color=SOLUK, lw=1)
    ax.plot([0, 4], v, color=renk)
    ax.set_xlim(0, 5); ax.set_ylim(-3.8, 3.8); ax.set_xticks([]); ax.set_yticks([])
    ax.text(5, 0.25, "t", ha="right", va="bottom", fontsize=12, color=SOLUK)
    ax.text(0.15, 3.7, "v", ha="left", va="top", fontsize=12, color=SOLUK)
    ax.set_title(bas, fontsize=11, color=YAZI)
    y = -2.6 if v[0] > 0 else 2.6
    ax.text(3.2, y, a, ha="center", va="center", fontsize=12, color=renk,
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=renk, lw=1))
fig.tight_layout(h_pad=1.2, w_pad=1.2)
kaydet(fig, __file__)
