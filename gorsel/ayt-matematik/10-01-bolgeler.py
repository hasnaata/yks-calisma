import sys; sys.path.insert(0, "tools")
from cizim import *

# Birim çemberde dört bölge ve koordinat işaretleri; eksen üstündeki noktalar ve açıları.
fig, ax = sekil(5.6, 5.2)
eksenler(ax, x=(-1.6, 1.7), y=(-1.5, 1.55), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for (bx, by, ad, isaret, renk) in ((0.46, 0.46, "I. bölge", "x > 0, y > 0", YESIL), (-0.46, 0.46, "II. bölge", "x < 0, y > 0", SARI),
                                   (-0.46, -0.4, "III. bölge", "x < 0, y < 0", KIRMIZI), (0.46, -0.4, "IV. bölge", "x > 0, y < 0", MAVI)):
    ax.text(bx, by + 0.09, ad, ha="center", va="center", color=renk, fontsize=12, fontweight="bold")
    ax.text(bx, by - 0.1, isaret, ha="center", va="center", color=renk, fontsize=10)
for (px, py, ad, dx, dy, ha) in ((1, 0, "0°  (1, 0)", 0.06, -0.2, "left"), (0, 1, "90°  (0, 1)", 0.07, 0.1, "left"),
                                 (-1, 0, "180°  (−1, 0)", -0.06, 0.1, "right"), (0, -1, "270°  (0, −1)", 0.07, -0.2, "left")):
    nokta(ax, px, py, renk=YAZI)
    ax.text(px + dx, py + dy, ad, ha=ha, fontsize=11.5, bbox=kutu)
ax.annotate("", xy=(np.cos(1.1) * 1.22, np.sin(1.1) * 1.22), xytext=(1.25, 0.12),
            arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4, connectionstyle="arc3,rad=0.25"))
ax.text(1.28, 0.62, "pozitif\nyön", color=SOLUK, fontsize=10)
kaydet(fig, __file__)
