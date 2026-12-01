import sys; sys.path.insert(0, "tools")
from cizim import *

# Düz engele 35°'lik açıyla gelen doğrusal dalgalar: dalga tepeleri, hız vektörleri, normal, i ve r.
i = np.radians(35)
d_gel = np.array([np.sin(i), -np.cos(i)]); d_yan = np.array([np.sin(i), np.cos(i)])
fig, ax = sekil(6.2, 4.2)
ax.set_aspect("equal"); ax.axis("off")
# engel
ax.add_patch(patches.Rectangle((-5.2, -0.35), 10.4, 0.35, facecolor="#e6e1d6", edgecolor=SOLUK, hatch="///", lw=0.8))
ax.text(4.9, -0.65, "engel", ha="right", va="top", fontsize=12, color=SOLUK)
# normal
ax.plot([0, 0], [0, 4.6], ls="--", color=SOLUK, lw=1.2); ax.text(0, 4.7, "normal (N)", ha="center", fontsize=12, color=SOLUK)
# ışınlar (hız vektörü doğrultuları)
P0 = -5.4 * d_gel
ax.annotate("", xy=(0, 0), xytext=P0, arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.annotate("", xy=5.4 * d_yan, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(*(P0 + np.array([-0.15, 0.15])), "v", fontsize=13, style="italic", ha="right")
ax.text(*(5.4 * d_yan + np.array([0.15, 0.15])), "v", fontsize=13, style="italic")
# dalga tepeleri
for t in (2.4, 3.4, 4.4):
    c = -t * d_gel; u = np.array([np.cos(i), np.sin(i)])
    p, q = c - 0.85 * u, c + 0.85 * u
    ax.plot([p[0], q[0]], [p[1], q[1]], color=MAVI, lw=2.6)
    c = t * d_yan; u = np.array([np.cos(i), -np.sin(i)])
    p, q = c - 0.85 * u, c + 0.85 * u
    ax.plot([p[0], q[0]], [p[1], q[1]], color=YESIL, lw=2.6)
ax.text(-4.9, 2.2, "gelen\ndalga", ha="center", fontsize=12, color=MAVI)
ax.text(4.9, 2.2, "yansıyan\ndalga", ha="center", fontsize=12, color=YESIL)
aci(ax, (0, 0), -d_gel, (0, 1), r=1.0, ad="i", renk=KIRMIZI)
aci(ax, (0, 0), (0, 1), d_yan, r=1.0, ad="r", renk=KIRMIZI)
ax.set_xlim(-5.8, 5.8); ax.set_ylim(-1.0, 5.2)
kaydet(fig, __file__)
