import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: y = log_2 x (a > 1, artan), (1, 0) ve (2, 1). Sağ: y = log_(1/2) x (0 < a < 1, azalan), (1, 0) ve (1/2, 1).
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6))
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for ax in (a1, a2):
    eksenler(ax, x=(-0.8, 5.4), y=(-3.2, 3.2))
    ax.set_xticks(range(1, 6)); ax.set_yticks(range(-3, 4)); ax.set_xticklabels([]); ax.set_yticklabels([])
xs = np.linspace(2 ** -3.2, 5.3, 300)
a1.plot(xs, np.log2(xs), color=MAVI); a2.plot(xs, -np.log2(xs), color=YESIL)
nokta(a1, 1, 0, renk=MAVI); nokta(a1, 2, 1, renk=MAVI)
a1.plot([2, 2], [0, 1], ":", color=SOLUK, lw=1.2); a1.plot([0, 2], [1, 1], ":", color=SOLUK, lw=1.2)
a1.text(0.95, -0.7, "1", fontsize=12); a1.text(1.95, -0.7, "a", fontsize=12); a1.text(-0.55, 0.85, "1", fontsize=12)
a1.text(-0.7, 3.05, "a > 1: artan", color=MAVI, fontsize=12, va="top", bbox=kutu)
nokta(a2, 1, 0, renk=YESIL); nokta(a2, 0.5, 1, renk=YESIL)
a2.plot([0.5, 0.5], [0, 1], ":", color=SOLUK, lw=1.2); a2.plot([0, 0.5], [1, 1], ":", color=SOLUK, lw=1.2)
a2.text(1.0, 0.25, "1", fontsize=12); a2.text(0.4, -0.7, "a", fontsize=12); a2.text(-0.55, 0.85, "1", fontsize=12)
a2.text(5.3, 3.05, "0 < a < 1: azalan", color=YESIL, fontsize=12, va="top", ha="right", bbox=kutu)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
