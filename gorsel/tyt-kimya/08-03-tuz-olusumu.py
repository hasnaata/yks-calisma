import sys; sys.path.insert(0, "tools")
from cizim import *

# Nötralleşme tanecik düzeyinde: HCl(suda) + NaOH(suda) -> Na+ ve Cl- iyonları + su; su buharlaşınca NaCl kristali kalır.
fig, ax = sekil(6.4, 5.6)
ax.set_aspect("equal"); ax.axis("off")
MOR = "#7d4f9e"
R = {"H$^+$": KIRMIZI, "Cl$^-$": YESIL, "Na$^+$": MOR, "OH$^-$": MAVI, "H$_2$O": SOLUK}
POS = [(0.45, 1.25), (1.25, 1.35), (0.85, 0.75), (0.4, 0.3), (1.3, 0.3)]

def beher(x0, y0, taneler, alt):
    ax.add_patch(patches.Rectangle((x0, y0), 1.7, 1.65, fc=MAVI_ACIK, ec="none", zorder=1))
    ax.plot([x0, x0, x0 + 1.7, x0 + 1.7], [y0 + 2.0, y0, y0, y0 + 2.0], color=SOLUK, lw=2, zorder=3)
    for (t, (dx, dy)) in zip(taneler, POS):
        ax.text(x0 + dx, y0 + dy + 0.05, t, ha="center", va="center", fontsize=12.5, color=R[t], fontweight="bold", zorder=4)
    ax.text(x0 + 0.85, y0 - 0.25, alt, ha="center", va="top", fontsize=11.5)

beher(0.0, 3.0, ["H$^+$", "Cl$^-$", "H$^+$", "Cl$^-$"], "HCl(suda)")
ax.text(2.05, 4.0, "+", ha="center", va="center", fontsize=20)
beher(2.4, 3.0, ["Na$^+$", "OH$^-$", "OH$^-$", "Na$^+$"], "NaOH(suda)")
ax.annotate("", xy=(4.75, 4.0), xytext=(4.25, 4.0), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2))
POS = [(0.42, 1.35), (1.28, 1.35), (0.42, 0.82), (1.28, 0.82), (0.42, 0.3), (1.28, 0.3)]
beher(4.9, 3.0, ["Na$^+$", "Cl$^-$", "H$_2$O", "H$_2$O", "Na$^+$", "Cl$^-$"], "NaCl(suda) + su")
# Net olay
ax.text(3.3, 1.95, "H$^+$ + OH$^-$ → H$_2$O      Na$^+$ ve Cl$^-$ çözeltide kalır",
        ha="center", va="center", fontsize=11.5)
# Buharlaştırma ve kristal
ax.annotate("", xy=(4.3, 0.75), xytext=(5.75, 1.6), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2,
            connectionstyle="arc3,rad=-0.3"))
ax.text(5.6, 0.8, "su\nbuharlaşırsa", ha="left", va="center", fontsize=11, color=SOLUK)
for i in range(4):
    for j in range(3):
        na = (i + j) % 2 == 0
        ax.add_patch(patches.Circle((1.9 + i * 0.55, 0.15 + j * 0.55), 0.17 if na else 0.25,
                                    fc=MOR if na else YESIL, ec="white", lw=1, zorder=3))
ax.text(1.55, 0.7, "NaCl(k)", ha="right", va="center", fontsize=12.5, fontweight="bold")
ax.text(1.55, 0.25, "küçük: Na$^+$\nbüyük: Cl$^-$", ha="right", va="top", fontsize=10.5, color=SOLUK)
ax.set_xlim(-0.3, 6.9); ax.set_ylim(-0.4, 5.2)
kaydet(fig, __file__)
