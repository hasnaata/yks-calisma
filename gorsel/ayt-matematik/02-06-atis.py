import sys; sys.path.insert(0, "tools")
from cizim import *

# h(t) = −5t² + 20t + 25. Başlangıç (0, 25), tepe T(2, 45), yere düşüş t = 5.
fig, ax = sekil(5.6, 4.0)
eksenler(ax, x=(-0.25, 6.0), y=(-2, 54))
for yazi in ax.texts[-2:]: yazi.remove()
ax.set_xticks(range(1, 6)); ax.set_xticklabels(["1", "2", "3", "4", "5"])
ax.set_yticks(range(5, 51, 5)); ax.set_yticklabels(["", "", "", "", "25", "", "", "", "45", ""])
ts = np.linspace(0, 5, 200); ax.plot(ts, -5 * ts**2 + 20 * ts + 25, color=MAVI)
ax.plot([2, 2], [0, 45], ":", color=SOLUK, lw=1.4); ax.plot([0, 2], [45, 45], ":", color=SOLUK, lw=1.4)
nokta(ax, 0, 25, renk=YESIL); nokta(ax, 2, 45, renk=KIRMIZI); nokta(ax, 5, 0, renk=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(2.15, 47.5, "T(2, 45) en yüksek", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(4.75, 4, "yere düşer", color=YESIL, fontsize=12, ha="right", bbox=kutu)
ax.text(6.1, 0, "t (s)", va="center", fontsize=12)
ax.text(0, 55.5, "h (m)", ha="center", fontsize=12)
kaydet(fig, __file__)
