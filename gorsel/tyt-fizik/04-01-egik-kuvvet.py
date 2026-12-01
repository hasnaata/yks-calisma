import sys; sys.path.insert(0, "tools")
from cizim import *

# Yatayla 37° açı yapan 50 N'lik kuvvet: yatay bileşen 40 N, düşey bileşen 30 N (ölçekli: 1 birim = 10 N).
def ok(p, q, renk, lw=2.6, stil="-|>"):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle=stil, color=renk, lw=lw, mutation_scale=18), zorder=6)
fig, ax = sekil(6, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-3.2, 6], [0, 0], color=SOLUK, lw=1.6)
for x in np.arange(-3.1, 6, 0.35):
    ax.plot([x, x - 0.25], [0, -0.25], color=CIZGI, lw=1)
ax.add_patch(patches.Rectangle((-2.6, 0), 2.6, 1.0, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8, zorder=3))
ax.text(-1.3, 0.5, "kızak", ha="center", va="center", color=SARI, fontsize=13, zorder=7)
o = (0, 0.5); c = np.cos(np.radians(37)); s = np.sin(np.radians(37))
ax.plot([o[0], o[0] + 4], [o[1], o[1] + 3], ":", color=SOLUK, lw=1.2)
ok(o, (o[0] + 4, o[1] + 3), MAVI); ax.text(o[0] + 2.0, o[1] + 2.15, "F = 50 N", color=MAVI, fontsize=13, ha="right")
ok(o, (o[0] + 4, o[1]), YESIL, lw=2.2); ax.text(o[0] + 2.0, -0.4, "40 N (iş yapar)", color=YESIL, fontsize=12, va="top", ha="center")
ok((o[0] + 4, o[1]), (o[0] + 4, o[1] + 3), KIRMIZI, lw=2.0); ax.text(o[0] + 4.15, o[1] + 1.5, "30 N\n(iş yapmaz)", color=KIRMIZI, fontsize=12, va="center")
aci(ax, o, (5, o[1]), (o[0] + 4, o[1] + 3), r=1.1, ad="37°")
ax.set_xlim(-3.3, 6.8); ax.set_ylim(-1.0, 3.9)
kaydet(fig, __file__)
