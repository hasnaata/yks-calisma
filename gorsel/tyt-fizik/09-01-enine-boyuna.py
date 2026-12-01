import sys; sys.path.insert(0, "tools")
from cizim import *

# Üstte gergin ipte enine dalga, altta sarmal yayda boyuna dalga.
fig, ax = sekil(6.2, 4.4); ax.axis("off"); ax.set_aspect("equal")
# Enine: ip
x = np.linspace(0, 6, 300)
y0 = 2.6
ax.plot(x, y0 + 0.5 * np.sin(2 * np.pi * x / 2.4), color=MAVI)
for xb in np.arange(0.3, 6, 0.6):
    ax.plot(xb, y0 + 0.5 * np.sin(2 * np.pi * xb / 2.4), "o", color=MAVI, ms=5)
ax.annotate("", xy=(0.6, y0 + 1.05), xytext=(0.6, y0 - 1.05), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=2))
ax.text(0.8, y0 + 0.95, "titreşim", color=KIRMIZI, fontsize=11)
ax.annotate("", xy=(7.4, y0), xytext=(6.3, y0), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2))
ax.text(6.85, y0 + 0.2, "yayılma", color=YESIL, fontsize=11, ha="center")
ax.text(-0.2, y0 + 1.35, "Enine dalga (ip)", fontsize=12, fontweight="bold")
# Boyuna: yay halkaları (sıkışma ve seyrelme)
y1 = 0.0
u = np.linspace(0, 6, 46)
xs = u + 0.28 * np.sin(2 * np.pi * u / 2.4)
for xi in xs:
    ax.plot([xi, xi], [y1 - 0.35, y1 + 0.35], color=MAVI, lw=1.6)
ax.plot([xs[0], xs[-1]], [y1, y1], color=CIZGI, lw=0.8)
# sıkışma / seyrelme etiketleri
for xk, ad in ((1.2, "sıkışma"), (2.4, "seyrelme"), (3.6, "sıkışma"), (4.8, "seyrelme")):
    ax.text(xk, y1 - 0.5, ad, ha="center", va="top", fontsize=10, color=SOLUK)
ax.annotate("", xy=(1.4, y1 + 0.75), xytext=(0.2, y1 + 0.75), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=2))
ax.text(1.55, y1 + 0.75, "titreşim", color=KIRMIZI, fontsize=11, va="center")
ax.annotate("", xy=(7.4, y1), xytext=(6.3, y1), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2))
ax.text(6.85, y1 + 0.2, "yayılma", color=YESIL, fontsize=11, ha="center")
ax.text(-0.2, y1 + 1.15, "Boyuna dalga (sarmal yay)", fontsize=12, fontweight="bold")
ax.set_xlim(-0.3, 7.6); ax.set_ylim(-1.0, 4.2)
kaydet(fig, __file__)
