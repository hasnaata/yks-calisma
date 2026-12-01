import sys; sys.path.insert(0, "tools")
from cizim import *

# Gergin ipte ilerleyen dalganın bir anlık görünümü: tepe, çukur, dalga boyu, genlik.
# Ölçek: λ = 4 birim, genlik = 1 birim.
fig, ax = sekil(6.2, 3.2); ax.axis("off")
lam, A = 4.0, 1.0
x = np.linspace(0, 8, 400)
ax.plot([-0.5, 8.0], [0, 0], color=SOLUK, ls="--", lw=1)
ax.text(8.1, 0, "denge\nkonumu", va="center", fontsize=10.5, color=SOLUK)
ax.plot(x, A * np.sin(2 * np.pi * x / lam), color=MAVI)
for xt in (1, 5):
    ax.plot(xt, A, "o", color=YESIL, ms=6); ax.text(xt + 0.15, A + 0.1, "tepe", color=YESIL, fontsize=11)
for xc in (3, 7):
    ax.plot(xc, -A, "o", color=KIRMIZI, ms=6); ax.text(xc + 0.15, -A - 0.25, "çukur", color=KIRMIZI, fontsize=11)
# λ: tepeden tepeye
ax.annotate("", xy=(5, 1.55), xytext=(1, 1.55), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.3))
for xt in (1, 5): ax.plot([xt, xt], [A + 0.05, 1.65], color=CIZGI, lw=1)
ax.text(3, 1.65, "λ (dalga boyu)", ha="center", va="bottom", fontsize=12)
# λ: çukurdan çukura
ax.annotate("", xy=(7, -1.65), xytext=(3, -1.65), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.3))
for xc in (3, 7): ax.plot([xc, xc], [-A - 0.05, -1.75], color=CIZGI, lw=1)
ax.text(5, -1.78, "λ", ha="center", va="top", fontsize=12)
# genlik
ax.annotate("", xy=(-0.4, A), xytext=(-0.4, 0), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.6))
ax.plot([-0.5, 1], [A, A], color=CIZGI, lw=1, ls=":")
ax.text(-0.55, 0.5, "genlik", ha="right", va="center", fontsize=11, color=SARI)
ax.annotate("", xy=(9.3, 0.75), xytext=(8.1, 0.75), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6))
ax.text(8.7, 0.95, "yayılma", ha="center", va="bottom", fontsize=10.5, color=SOLUK)
ax.set_xlim(-2.2, 9.6); ax.set_ylim(-2.3, 2.2)
kaydet(fig, __file__)
