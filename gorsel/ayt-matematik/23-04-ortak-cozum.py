import sys; sys.path.insert(0, "tools")
from cizim import *

# Çember x² + y² − 2x + 4y − 4 = 0: M(1, −2), r = 3. Doğru y = x.
# Ortak çözüm: x² + x − 2 = 0, kökler 1 ve −2; kesim noktaları (1, 1) ve (−2, −2).
fig, ax = sekil(5.4, 5.4)
eksenler(ax, x=(-3.6, 5.2), y=(-5.6, 2.8))
ax.set_aspect("equal")
ax.set_xticks(range(-3, 6)); ax.set_xticklabels(["", "−2", "", "", "1", "", "", "", ""])
ax.set_yticks(range(-5, 3)); ax.set_yticklabels(["", "", "", "−2", "", "", "1", ""])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(1 + 3 * np.cos(t), -2 + 3 * np.sin(t), color=YAZI, lw=2)
xs = np.array([-3.4, 2.6]); ax.plot(xs, xs, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for (px, py) in ((1, 1), (-2, -2)):
    ax.plot([px, px], [0, py], ":", color=KIRMIZI, lw=1.4)
nokta(ax, 1, 1, renk=KIRMIZI); nokta(ax, -2, -2, renk=KIRMIZI)
ax.text(1.25, 1.25, "(1, 1)", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(-2.25, -2.3, "(−2, −2)", color=KIRMIZI, fontsize=12, ha="right", va="top", bbox=kutu)
nokta(ax, 1, -2, renk=YAZI); ax.text(1.2, -2.3, "M(1, −2)", fontsize=12, va="top", bbox=kutu)
ax.text(2.2, 2.3, "y = x", color=MAVI, fontsize=13, bbox=kutu)
ax.text(3.3, -4.9, "r = 3", fontsize=13, bbox=kutu)
kaydet(fig, __file__)
