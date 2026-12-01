import sys; sys.path.insert(0, "tools")
from cizim import *

# P dalgası (boyuna): tanecikler yayılma doğrultusunda sıklaşıp seyrelir.
# S dalgası (enine): tanecikler yayılma doğrultusuna dik titreşir.
fig, (a, b) = plt.subplots(2, 1, figsize=(6, 5.0))
for ax in (a, b):
    ax.set_xlim(-0.3, 10.6); ax.set_ylim(-1.6, 1.6); ax.axis("off")
a.set_ylim(-1.6, 2.1)
x0 = np.linspace(0, 9.6, 25)
# P: denge konumundan x yönünde kayma
xp = x0 + 0.28 * np.sin(2 * np.pi * x0 / 3.2)
for y in (-0.7, 0, 0.7):
    a.plot(xp, np.full_like(xp, y), "o", color=MAVI, markersize=6)
a.text(-0.3, 2.05, "P dalgası (boyuna)", fontsize=13, fontweight="bold", va="top")
a.annotate("", xy=(10.5, 0), xytext=(9.8, 0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2))
a.text(10.15, -0.35, "yayılma", fontsize=10, color=KIRMIZI, ha="center", va="top")
a.annotate("", xy=(5.8, -1.3), xytext=(4.6, -1.3), arrowprops=dict(arrowstyle="<|-|>", color=YESIL, lw=2))
a.text(6.0, -1.3, "tanecik titreşimi", fontsize=11, color=YESIL, va="center")
# sıkışma ve seyrelme etiketleri
a.text(1.6, 1.0, "sıkışma", fontsize=10, color=SOLUK, ha="center")
a.text(3.2, 1.0, "seyrelme", fontsize=10, color=SOLUK, ha="center")
# S: y yönünde kayma
xs = x0
ys = 0.75 * np.sin(2 * np.pi * xs / 4.8)
b.plot(xs, ys, color=CIZGI, lw=1.2, zorder=1)
b.plot(xs, ys, "o", color=MAVI, markersize=6, zorder=2)
b.text(-0.3, 1.55, "S dalgası (enine)", fontsize=13, fontweight="bold", va="top")
b.annotate("", xy=(10.5, 0), xytext=(9.8, 0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2))
b.text(10.15, -0.35, "yayılma", fontsize=10, color=KIRMIZI, ha="center", va="top")
b.annotate("", xy=(6.0, 1.45), xytext=(6.0, -1.45), arrowprops=dict(arrowstyle="<|-|>", color=YESIL, lw=2))
b.text(5.75, -1.3, "tanecik titreşimi", fontsize=11, color=YESIL, va="center", ha="right")
fig.subplots_adjust(hspace=0.15)
kaydet(fig, __file__)
