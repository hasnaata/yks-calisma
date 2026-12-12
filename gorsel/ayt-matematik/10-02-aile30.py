import sys; sys.path.insert(0, "tools")
from cizim import *

# 30°, 150°, 210°, 330° noktaları: eksenlere ve orijine göre simetrik; koordinatların mutlak değeri aynı.
fig, ax = sekil(6.0, 4.6)
eksenler(ax, x=(-2.5, 2.55), y=(-1.35, 1.4), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
x, y = np.sqrt(3) / 2, 0.5
ax.plot([x, -x, -x, x, x], [y, y, -y, -y, y], "--", color=SOLUK, lw=1.2)
veri = ((30, x, y, KIRMIZI, r"$\left(\dfrac{\sqrt{3}}{2},\ \dfrac{1}{2}\right)$", "left"),
        (150, -x, y, SARI, r"$\left(-\dfrac{\sqrt{3}}{2},\ \dfrac{1}{2}\right)$", "right"),
        (210, -x, -y, YESIL, r"$\left(-\dfrac{\sqrt{3}}{2},\ -\dfrac{1}{2}\right)$", "right"),
        (330, x, -y, MAVI, r"$\left(\dfrac{\sqrt{3}}{2},\ -\dfrac{1}{2}\right)$", "left"))
for d, px, py, r, et, ha in veri:
    ax.plot([0, px], [0, py], color=r, lw=1.6)
    nokta(ax, px, py, renk=r)
    dx = 0.26 if ha == "left" else -0.26
    ax.text(px + dx, py + (0.2 if py > 0 else -0.2), f"{d}°", color=r, fontsize=13, ha=ha, va="center", fontweight="bold")
    ax.text(px + dx, py + (-0.12 if py > 0 else 0.12), et, color=r, fontsize=12, ha=ha, va="center")
ax.text(0.04, -0.24, "O", fontsize=12, ha="left")
kaydet(fig, __file__)
