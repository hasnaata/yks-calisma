import sys; sys.path.insert(0, "tools")
from cizim import *

# Akdeniz kıyısından Toros Dağları'nın zirvesine doğru bitki kuşakları (şematik kesit).
# Maki kıyıdan yaklaşık 1.000 m'ye, asıl orman kuşağı 1.000-2.000 m, üstünde alpin çayırlar.
fig, ax = sekil(6.4, 3.8)
x = np.linspace(0, 10, 400)
y = 2800 * (x / 10) ** 1.25                       # kıyıdan (0 m) zirveye (2.800 m) yükselen yamaç
ax.fill_between(x, 0, y, color="#efede8", zorder=1)
kusaklar = [(0, 1000, "#7fbf8f", YESIL, "Maki"),
            (1000, 2000, YESIL, YESIL, "Orman: kızılçam,\nkaraçam, köknar, sedir"),
            (2000, 2800, "#d9a400", SARI, "Alpin çayır")]
for alt, ust, cizgi, renk, ad in kusaklar:
    m = (y >= alt) & (y <= ust)
    ax.plot(x[m], y[m], color=cizgi, lw=9, solid_capstyle="butt", zorder=2)
    if ust < 2800: ax.axhline(ust, color=CIZGI, lw=0.8, ls="--", zorder=0)
    orta = (alt + ust) / 2
    xo = 10 * (orta / 2800) ** (1 / 1.25)
    ax.text(xo - 0.7, orta + 120, ad, ha="right", va="center", fontsize=11, color=renk)
ax.fill_between([-1.4, 0], -150, 0, color="#dcebf7", zorder=0)
ax.text(-0.7, -330, "Akdeniz", ha="center", va="top", fontsize=11, color=MAVI)
ax.set_xlim(-1.5, 10.3); ax.set_ylim(-600, 3000)
ax.set_xticks([]); ax.set_yticks([0, 1000, 2000]); ax.set_yticklabels(["0 m", "1.000 m", "2.000 m"])
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
