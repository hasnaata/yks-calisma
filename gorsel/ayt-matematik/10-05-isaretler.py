import sys; sys.path.insert(0, "tools")
from cizim import *

# Birim çemberde dört bölge: her bölgede pozitif olan fonksiyonlar ve P(cos α, sin α) noktasının işaretleri.
fig, ax = sekil(5.6, 5.4)
eksenler(ax, x=(-1.75, 1.8), y=(-1.6, 1.65), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
bilgi = ((0.45, 0.42, "I. bölge", "hepsi +", YESIL),
         (-0.45, 0.42, "II. bölge", "sin +", SARI),
         (-0.45, -0.42, "III. bölge", "tan, cot +", KIRMIZI),
         (0.45, -0.42, "IV. bölge", "cos +", MAVI))
for (bx, by, ad, s1, renk) in bilgi:
    ax.text(bx, by + 0.1, ad, ha="center", va="center", color=renk, fontsize=12, fontweight="bold")
    ax.text(bx, by - 0.1, s1, ha="center", va="center", color=renk, fontsize=12)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for (px, py, ad, dx, dy, ha) in ((1, 0, "0°", 0.06, -0.2, "left"), (0, 1, "90°", 0.07, 0.08, "left"),
                                 (-1, 0, "180°", -0.06, 0.08, "right"), (0, -1, "270°", 0.07, -0.2, "left")):
    nokta(ax, px, py, renk=YAZI)
    ax.text(px + dx, py + dy, ad, ha=ha, fontsize=11.5, bbox=kutu)
ax.text(1.2, 1.25, "x: cos α\ny: sin α", color=SOLUK, fontsize=10.5, ha="left")
kaydet(fig, __file__)
