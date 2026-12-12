import sys; sys.path.insert(0, "tools")
from cizim import *

# Konum: x(t) = 2t² (metre, saniye). t0 = 1 → x = 2; t = 3 → x = 18. Ortalama hız = 16/2 = 8 m/s (kiriş eğimi).
fig, ax = sekil(5.6, 4.2)
ax.set_xlim(0, 4.1); ax.set_ylim(0, 24)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot(1, 0, ">", color=SOLUK, transform=ax.get_yaxis_transform(), clip_on=False, markersize=6)
ax.plot(0, 1, "^", color=SOLUK, transform=ax.get_xaxis_transform(), clip_on=False, markersize=6)
ax.set_xticks([1, 3]); ax.set_xticklabels(["$t_0 = 1$", "$t = 3$"])
ax.set_yticks([2, 18]); ax.set_yticklabels(["2", "18"])
ts = np.linspace(0, 3.35, 200); ax.plot(ts, 2 * ts**2, color=MAVI)
ax.text(2.45, 15, "x(t) = 2t²", color=MAVI, fontsize=13, ha="right")
# kiriş
xs = np.array([0.55, 3.45]); ax.plot(xs, 8 * (xs - 1) + 2, color=KIRMIZI, lw=1.8)
ax.text(3.5, 23.2, "kiriş", color=KIRMIZI, fontsize=12, va="center")
for (px, py) in ((1, 2), (3, 18)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2); ax.plot([0, px], [py, py], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 2, renk=MAVI); nokta(ax, 3, 18, renk=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.plot([1, 3], [2, 2], "--", color=SARI, lw=1.8); ax.plot([3, 3], [2, 18], "--", color=SARI, lw=1.8)
ax.text(2.0, 0.6, "Δt = 2", color=SARI, fontsize=12, ha="center", bbox=kutu)
ax.text(3.08, 9.5, "Δx = 16", color=SARI, fontsize=12, ha="left", bbox=kutu)
ax.text(4.08, 1.0, "t (s)", ha="right", fontsize=12, color=SOLUK)
ax.text(0.08, 23.2, "x (m)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
