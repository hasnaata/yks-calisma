import sys; sys.path.insert(0, "tools")
from cizim import *

# Su dolu kapta kenarı 10 cm olan küp; üst yüzü 20 cm, alt yüzü 30 cm derinlikte (1 birim = 10 cm).
# Ok uzunlukları kuvvetlerle orantılı: 20 N -> 1,0 birim, 30 N -> 1,5 birim.
fig, ax = sekil(5.4, 4.6)
ax.set_aspect("equal"); ax.axis("off")
W, H = 6.0, 5.0
ax.add_patch(patches.Rectangle((0, 0), W, H, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0, 0, W, W], [H + 0.6, 0, 0, H + 0.6], color=YAZI, lw=2)
ax.plot([0, W], [H, H], color=MAVI, lw=1.4)
x0, yt = 2.5, H - 2.0          # küpün sol kenarı, üst yüzü
ax.add_patch(patches.Rectangle((x0, yt - 1), 1, 1, facecolor="#8f959e", edgecolor=YAZI, lw=1.5, zorder=3))
cx = x0 + 0.5
# üst yüz: 20 N aşağı
ax.annotate("", xy=(cx, yt + 0.02), xytext=(cx, yt + 1.0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2), zorder=4)
ax.text(cx + 0.15, yt + 0.6, "20 N", color=KIRMIZI, fontsize=12, va="center")
# alt yüz: 30 N yukarı
ax.annotate("", xy=(cx, yt - 1.02), xytext=(cx, yt - 2.5), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2.2), zorder=4)
ax.text(cx + 0.15, yt - 1.8, "30 N", color=YESIL, fontsize=12, va="center")
# yan yüzler: eşit, zıt
ax.annotate("", xy=(x0 - 0.02, yt - 0.5), xytext=(x0 - 1.0, yt - 0.5), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.8))
ax.annotate("", xy=(x0 + 1.02, yt - 0.5), xytext=(x0 + 2.0, yt - 0.5), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.8))
ax.text(x0 - 0.55, yt - 0.35, "eşit", color=SOLUK, fontsize=11, ha="center", va="bottom")
ax.text(x0 + 1.55, yt - 0.35, "eşit", color=SOLUK, fontsize=11, ha="center", va="bottom")
# derinlik ölçüleri (solda)
ax.annotate("", xy=(0.6, yt), xytext=(0.6, H), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.2))
ax.text(0.72, (yt + H) / 2, "20 cm", color=MAVI, fontsize=11, va="center")
ax.annotate("", xy=(5.4, yt - 1), xytext=(5.4, H), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.2))
ax.text(5.28, (yt - 1 + H) / 2, "30 cm", color=MAVI, fontsize=11, va="center", ha="right")
ax.plot([0.45, x0], [yt, yt], ls=":", color=MAVI, lw=1)
ax.plot([x0 + 1, 5.55], [yt - 1, yt - 1], ls=":", color=MAVI, lw=1)
ax.text(W - 0.15, 0.2, "su", ha="right", fontsize=12, color=MAVI)
ax.text(x0 + 1.12, yt - 1.1, "10 cm", fontsize=10, color=SOLUK, va="top")
ax.set_xlim(-0.2, W + 0.2); ax.set_ylim(-0.2, H + 0.7)
kaydet(fig, __file__)
