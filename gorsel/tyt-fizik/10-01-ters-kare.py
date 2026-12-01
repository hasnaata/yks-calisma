import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda noktasal kaynak: uzaklık 2 ve 3 katına çıkınca ışık aynı demette 4 ve 9 kat alana yayılır.
# Sağda paralel ışık demeti: perde nerede olursa olsun aydınlanma aynıdır.
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.4), gridspec_kw=dict(width_ratios=[1.15, 1]))
for ax in (a1, a2):
    ax.axis("off"); ax.set_aspect("equal")
# noktasal kaynak
for s in (1, -1):
    a1.plot([0, 3.25], [0, s * 1.625], color=SARI, lw=1.3, ls="--")
for x, ad in ((1, r"$E$"), (2, r"$E/4$"), (3, r"$E/9$")):
    a1.plot([x, x], [-x / 2, x / 2], color=MAVI, lw=3, solid_capstyle="butt")
    a1.text(x, x / 2 + 0.22, ad, ha="center", va="bottom", fontsize=12, color=MAVI)
    a1.text(x, -1.95, {1: "d", 2: "2d", 3: "3d"}[x], ha="center", va="top", fontsize=12)
a1.plot(0, 0, "o", color=SARI, markersize=11, zorder=5)
a1.text(0, 0.3, "I", ha="center", fontsize=13)
a1.set_xlim(-0.4, 3.5); a1.set_ylim(-2.4, 2.4)
a1.set_title("Noktasal kaynak", fontsize=12)
# paralel demet
for y in np.arange(-1.2, 1.21, 0.4):
    a2.annotate("", xy=(3.1, y), xytext=(0, y), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.2))
for x, ad in ((1, r"$E_1$"), (2.3, r"$E_2$")):
    a2.plot([x, x], [-1.4, 1.4], color=MAVI, lw=3)
    a2.text(x, 1.62, ad, ha="center", va="bottom", fontsize=12, color=MAVI)
a2.text(1.65, -1.95, r"$E_1 = E_2$", ha="center", va="top", fontsize=12)
a2.set_xlim(-0.2, 3.3); a2.set_ylim(-2.4, 2.4)
a2.set_title("Paralel ışık demeti", fontsize=12)
fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
