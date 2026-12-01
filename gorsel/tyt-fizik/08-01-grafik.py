import sys; sys.path.insert(0, "tools")
from cizim import *
from matplotlib.ticker import FuncFormatter

# F = 600 N sabitken basınç - yüzey alanı grafiği: P = F / S
fig, ax = sekil(5.6, 3.9)
S = np.linspace(0.012, 0.062, 200)
ax.plot(S, 600 / S / 1000, color=MAVI)
for s, ad, renk in ((0.02, "tek ayak", KIRMIZI), (0.04, "iki ayak", YESIL)):
    p = 600 / s / 1000
    ax.plot([s, s], [0, p], color=renk, lw=1.2, ls="--"); ax.plot([0, s], [p, p], color=renk, lw=1.2, ls="--")
    ax.plot(s, p, "o", color=renk, markersize=7, zorder=5)
    ax.text(s + 0.002, p + 1.5, ad, color=renk, fontsize=12)
ax.set_xlim(0, 0.065); ax.set_ylim(0, 52)
ax.set_xticks([0.01, 0.02, 0.03, 0.04, 0.05, 0.06]); ax.set_yticks([0, 10, 15, 20, 30, 40, 50])
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.2f}".replace(".", ",")))
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Yüzey alanı S (m²)"); ax.set_ylabel("Basınç P (kPa)")
ax.text(0.045, 40, "F = 600 N", fontsize=12, color=MAVI)
kaydet(fig, __file__)
