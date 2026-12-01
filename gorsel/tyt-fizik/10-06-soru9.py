import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: K ortamından L ortamına geçen ışın normalden uzaklaşır (35° → 55°).
fig, ax = sekil(4.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.fill_between([-2.2, 2.2], 0, 1.8, color=MAVI_ACIK); ax.fill_between([-2.2, 2.2], -1.8, 0, color=YESIL_ACIK)
ax.plot([-2.2, 2.2], [0, 0], color=MAVI, lw=2)
ax.plot([0, 0], [-1.8, 1.8], color=KIRMIZI, lw=1.1, ls="--")
ax.text(0.08, 1.8, "N", ha="left", va="top", fontsize=12, color=KIRMIZI)
gi, ki = np.radians(35), np.radians(55)
A = (-2.0 * np.sin(gi), 2.0 * np.cos(gi)); B = (2.1 * np.sin(ki), -2.1 * np.cos(ki))
ax.annotate("", xy=(0, 0), xytext=A, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.2, mutation_scale=15))
ax.annotate("", xy=B, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.2, mutation_scale=15))
ax.text(-2.05, 0.2, "K", ha="left", va="bottom", fontsize=14)
ax.text(-2.05, -0.25, "L", ha="left", va="top", fontsize=14)
ax.set_xlim(-2.2, 2.2); ax.set_ylim(-1.85, 1.85)
kaydet(fig, __file__)
