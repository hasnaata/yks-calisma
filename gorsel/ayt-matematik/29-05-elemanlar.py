import sys; sys.path.insert(0, "tools")
from cizim import *

# Küre: merkez O, yarıçap r, büyük çember (merkezden geçen kesit), bir küre çemberi (merkezden geçmeyen kesit).
R, E = 3.0, 0.7
fig, ax = sekil(6, 4.6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2))
# büyük çember: ön yarı düz, arka yarı kesikli
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=180, theta2=360, color=YESIL, lw=2))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=0, theta2=180, color=YESIL, lw=1.6, ls="--"))
# küre çemberi: merkezden 2 birim yukarıda, yarıçapı √(9-4)=√5
k = 2.0; rk = np.sqrt(R**2 - k**2); ek = E * rk / R
ax.add_patch(patches.Arc((0, k), 2 * rk, 2 * ek, theta1=180, theta2=360, color=SARI, lw=2))
ax.add_patch(patches.Arc((0, k), 2 * rk, 2 * ek, theta1=0, theta2=180, color=SARI, lw=1.6, ls="--"))
# yarıçap OA
nokta(ax, 0, 0, "")
ax.text(-0.15, 0.12, "O", ha="right", va="bottom", fontsize=14)
ax.plot([0, R], [0, 0], color=KIRMIZI, lw=2)
nokta(ax, R, 0, "", renk=KIRMIZI)
ax.text(R + 0.15, 0.05, "A", ha="left", va="center", fontsize=14)
ax.text(R / 2, 0.12, "r", ha="center", va="bottom", fontsize=15, color=KIRMIZI)
# etiketler
ax.annotate("küre çemberi", xy=(rk * 0.75, k - ek * 0.66), xytext=(R + 0.6, k + 0.6), color=SARI, fontsize=13,
            arrowprops=dict(arrowstyle="-", color=SARI, lw=1.2), va="center")
ax.annotate("büyük çember", xy=(R * 0.6, -E * 0.8), xytext=(R + 0.6, -1.6), color=YESIL, fontsize=13,
            arrowprops=dict(arrowstyle="-", color=YESIL, lw=1.2), va="center")
ax.text(-R + 0.1, -R + 0.1, "küre", color=MAVI, fontsize=13, ha="left")
ax.set_xlim(-R - 0.3, R + 4.0); ax.set_ylim(-R - 0.3, R + 0.3)
kaydet(fig, __file__)
