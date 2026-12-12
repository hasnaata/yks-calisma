import sys; sys.path.insert(0, "tools")
from cizim import *

# 405° = 360° + 45°: bir tam tur ve 45° daha. Bitiş kenarı 45°'lik açınınkiyle aynıdır; esas ölçü 45°.
fig, ax = sekil(4.8, 4.2)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.5, 1.9); ax.set_ylim(-1.35, 1.6)
ax.annotate("", xy=(1.7, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2))
t = np.radians(45)
ax.annotate("", xy=(1.7 * np.cos(t), 1.7 * np.sin(t)), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2))
# spiral: 0 → 405°, yarıçap 0,35'ten 1,15'e
u = np.linspace(0, np.radians(405), 500)
r = 0.35 + 0.8 * u / u[-1]
ax.plot(r[:-15] * np.cos(u[:-15]), r[:-15] * np.sin(u[:-15]), color=KIRMIZI, lw=1.8)
ax.annotate("", xy=(r[-1] * np.cos(u[-1]), r[-1] * np.sin(u[-1])), xytext=(r[-16] * np.cos(u[-16]), r[-16] * np.sin(u[-16])),
            arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8))
ax.plot(0, 0, "o", color=YAZI, markersize=5)
ax.text(1.75, -0.1, "başlangıç\nkenarı", color=MAVI, fontsize=11, ha="center", va="top")
ax.text(1.25, 1.35, "bitiş kenarı", color=YESIL, fontsize=11, ha="left", va="bottom")
ax.text(-1.35, 1.35, "405° = 360° + 45°", color=KIRMIZI, fontsize=13, ha="left")
ax.text(-1.35, -1.3, "esas ölçü: 45°", color=YESIL, fontsize=13, ha="left", fontweight="bold")
kaydet(fig, __file__)
