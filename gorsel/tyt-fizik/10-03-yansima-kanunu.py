import sys; sys.path.insert(0, "tools")
from cizim import *

# Yansıma kanunu: gelme açısı i = 40°, yansıma açısı r = 40°; yüzeyle yapılan açılar 50°.
fig, ax = sekil(5.6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.fill_between([-3, 3], -0.25, 0, color=MAVI_ACIK)
ax.plot([-3, 3], [0, 0], color=MAVI, lw=3)
ax.text(2.95, -0.45, "yansıtıcı yüzey", ha="right", va="top", fontsize=11, color=MAVI)
ax.plot([0, 0], [0, 2.9], color=KIRMIZI, lw=1.3, ls="--")
ax.text(0, 3.0, "N (normal)", ha="center", va="bottom", fontsize=11, color=KIRMIZI)

t = np.radians(40); L = 2.8
A = (-L * np.sin(t), L * np.cos(t)); B = (L * np.sin(t), L * np.cos(t))
ax.annotate("", xy=(0, 0), xytext=A, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.2, mutation_scale=16))
ax.annotate("", xy=(-0.5 * A[0], -0.5 * A[1]), xytext=(0, 0), arrowprops=dict(arrowstyle="-", color=SARI, lw=0))
ax.annotate("", xy=B, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.2, mutation_scale=16))
ax.text(A[0] - 0.1, A[1] + 0.1, "gelen ışın", ha="right", va="bottom", fontsize=11)
ax.text(B[0] + 0.1, B[1] + 0.1, "yansıyan ışın", ha="left", va="bottom", fontsize=11)
aci(ax, (0, 0), (0, 1), A, r=1.0, ad="i", renk=KIRMIZI)
aci(ax, (0, 0), B, (0, 1), r=1.0, ad="r", renk=KIRMIZI)
aci(ax, (0, 0), A, (-1, 0), r=0.55, ad="", renk=YESIL)
aci(ax, (0, 0), (1, 0), B, r=0.55, ad="", renk=YESIL)
ax.text(-0.95, 0.3, "α", color=YESIL, fontsize=12, ha="center", va="center")
ax.text(0.95, 0.3, "β", color=YESIL, fontsize=12, ha="center", va="center")
ax.text(0, -0.95, "i = r = 40°      α = β = 50°", ha="center", va="top", fontsize=12)
ax.set_xlim(-3.1, 3.1); ax.set_ylim(-1.4, 3.4)
kaydet(fig, __file__)
