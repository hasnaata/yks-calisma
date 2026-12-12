import sys; sys.path.insert(0, "tools")
from cizim import *

# Birim çemberin I. bölgesi: 30°, 45°, 60° noktaları ve koordinatları.
fig, ax = sekil(5.6, 5.2)
eksenler(ax, x=(-0.12, 1.75), y=(-0.12, 1.38), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, np.pi / 2, 200)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
renkler = {30: KIRMIZI, 45: YESIL, 60: SARI}
etiket = {30: r"$\left(\dfrac{\sqrt{3}}{2},\ \dfrac{1}{2}\right)$", 45: r"$\left(\dfrac{\sqrt{2}}{2},\ \dfrac{\sqrt{2}}{2}\right)$",
          60: r"$\left(\dfrac{1}{2},\ \dfrac{\sqrt{3}}{2}\right)$"}
konum = {30: (0.93, 0.46), 45: (0.78, 0.78), 60: (0.55, 1.12)}
for d, r in renkler.items():
    a = np.radians(d); px, py = np.cos(a), np.sin(a)
    ax.plot([0, px], [0, py], color=r, lw=1.6)
    ax.plot([px, px], [0, py], ":", color=r, lw=1.2)
    nokta(ax, px, py, renk=r)
    ax.text(konum[d][0] + 0.05, konum[d][1] + 0.02, f"{d}°  " + etiket[d], color=r, fontsize=14, va="center")
    ax.add_patch(patches.Arc((0, 0), 0.18 + d / 250, 0.18 + d / 250, theta1=0, theta2=d, color=r, lw=1.3))
nokta(ax, 1, 0, renk=YAZI); ax.text(1.03, -0.09, "1", fontsize=12)
nokta(ax, 0, 1, renk=YAZI); ax.text(-0.04, 1.03, "1", fontsize=12, ha="right")
ax.text(-0.03, -0.09, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
