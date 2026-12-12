import sys; sys.path.insert(0, "tools")
from cizim import *

# x(t) = 2t², P(1, 2). Kirişler: t = 3 (eğim 8), t = 2 (eğim 6), t = 1,5 (eğim 5). Teğet: eğim 4, y = 4t − 2.
fig, ax = sekil(5.6, 4.4)
ax.set_xlim(0, 3.6); ax.set_ylim(-3, 20)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position("zero")
ax.plot(1, 0, ">", color=SOLUK, transform=ax.get_yaxis_transform(), clip_on=False, markersize=6)
ax.plot(0, 1, "^", color=SOLUK, transform=ax.get_xaxis_transform(), clip_on=False, markersize=6)
ax.set_xticks([1, 1.5, 2, 3]); ax.set_xticklabels(["1", "1,5", "2", "3"])
ax.set_yticks([2]); ax.set_yticklabels(["2"])
ts = np.linspace(0, 3.1, 200); ax.plot(ts, 2 * ts**2, color=MAVI, lw=2.4)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
renkler = [("#c98a8a", 3, 8), ("#c0504a", 2, 6), (KIRMIZI, 1.5, 5)]
for renk, t, m in renkler:
    xs = np.array([0.6, t + 0.25]); ax.plot(xs, m * (xs - 1) + 2, color=renk, lw=1.4)
    nokta(ax, t, 2 * t**2, renk=renk)
ax.text(3.28, 19.5, "eğim 8", color="#c98a8a", fontsize=11, va="center", bbox=kutu)
ax.text(2.27, 10.4, "eğim 6", color="#c0504a", fontsize=11, va="center", bbox=kutu)
ax.annotate("eğim 5", xy=(1.65, 5.25), xytext=(2.25, 2.6), color=KIRMIZI, fontsize=11, va="center", arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=1))
xs = np.array([0.25, 3.3]); ax.plot(xs, 4 * xs - 2, color=YESIL, lw=2.2)
ax.text(3.3, 12.2, "teğet\neğim 4", color=YESIL, fontsize=12, ha="center", va="top", bbox=kutu)
ax.plot([1, 1], [0, 2], ":", color=SOLUK, lw=1.2); ax.plot([0, 1], [2, 2], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 2, renk=MAVI)
ax.text(0.82, 3.0, "P", color=MAVI, fontsize=13, ha="right")
ax.text(3.58, 0.6, "t", ha="right", fontsize=12, color=SOLUK)
ax.text(0.08, 19.2, "x", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
