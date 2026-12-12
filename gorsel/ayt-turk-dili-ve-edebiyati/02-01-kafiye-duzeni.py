import sys; sys.path.insert(0, "tools")
from cizim import *

duzenler = [
    ("Düz", "aaaa", "aaab da olur"),
    ("Mâni tipi", "aaba", ""),
    ("Çapraz", "abab", ""),
    ("Sarmal", "abba", ""),
    ("Örüşük", "aba bcb cdc", ""),
]
renk = {"a": (MAVI, MAVI_ACIK), "b": (YESIL, YESIL_ACIK), "c": (SARI, SARI_ACIK), "d": (KIRMIZI, KIRMIZI_ACIK)}

fig, ax = sekil(6.5, 5.2)
ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(-11.6, 1.2)
for i, (ad, sema, not_) in enumerate(duzenler):
    x = i * 2.0 + 0.1
    ax.text(x + 0.85, 0.6, ad, ha="center", va="center", fontsize=12, fontweight="bold")
    y = -0.4
    for ch in sema:
        if ch == " ":
            y -= 0.45
            continue
        k, a = renk[ch]
        ax.add_patch(patches.FancyBboxPatch((x, y - 0.32), 1.25, 0.64, boxstyle="round,pad=0.02,rounding_size=0.12",
                                            facecolor=a, edgecolor=k, linewidth=1.2))
        ax.plot([x + 0.15, x + 1.05], [y, y], color=SOLUK, lw=1.4, ls=(0, (2, 2)))
        ax.text(x + 1.5, y, ch, ha="left", va="center", fontsize=14, color=k, fontweight="bold")
        y -= 0.9
    if not_:
        ax.text(x + 0.85, y + 0.2, not_, ha="center", va="center", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
