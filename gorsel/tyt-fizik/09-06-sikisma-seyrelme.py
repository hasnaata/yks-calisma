import sys; sys.path.insert(0, "tools")
from cizim import *

# Boyuna ses dalgası: hava taneciklerinin sıkıştığı ve seyreldiği bölgeler, altta basınç değişimi.
lam = 6.0
fig, ax = sekil(6.2, 4.4)
ax.axis("off")
x0 = np.arange(0.1, 14.0, 0.16)
x = x0 - 0.8 * np.sin(2 * np.pi * x0 / lam)   # sıkışma: x = 0, 6, 12
for xi in x:
    ax.plot([xi, xi], [2.2, 4.0], color=MAVI, lw=1.1)
# sıkışma / seyrelme etiketleri
for xc in (6, 12):
    ax.text(xc, 4.25, "sıkışma", ha="center", fontsize=11, color=KIRMIZI)
for xc in (3, 9):
    ax.text(xc, 4.25, "seyrelme", ha="center", fontsize=11, color=SOLUK)
# lambda
ax.annotate("", xy=(12, 1.85), xytext=(6, 1.85), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.5))
ax.text(9, 1.55, "λ", ha="center", va="top", fontsize=14, color=KIRMIZI)
# basınç eğrisi
xs = np.linspace(0, 14, 500)
p = 0.55 + 0.45 * np.cos(2 * np.pi * xs / lam)
ax.plot([0, 14], [0.55 - 0.15, 0.55 - 0.15], color=SOLUK, lw=0.8, ls=":")
ax.plot(xs, p - 0.15, color=YESIL, lw=2)
ax.text(14.15, 0.85, "yüksek\nbasınç", fontsize=10, color=YESIL, va="center")
ax.text(14.15, -0.05, "alçak\nbasınç", fontsize=10, color=YESIL, va="center")
# yönler
ax.annotate("", xy=(13.8, 5.7), xytext=(10.8, 5.7), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(10.5, 5.7, "dalganın yayılma yönü", ha="right", va="center", fontsize=11)
ax.annotate("", xy=(13.8, 5.05), xytext=(12.2, 5.05), arrowprops=dict(arrowstyle="<|-|>", color=SARI, lw=1.6))
ax.text(10.5, 5.05, "taneciklerin titreşimi", ha="right", va="center", fontsize=11, color=SARI)
ax.set_xlim(-0.2, 16.0); ax.set_ylim(-0.4, 6.0)
kaydet(fig, __file__)
