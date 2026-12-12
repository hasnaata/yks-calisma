import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: y = x² − 2x − 3 (a = 1 > 0). Sağ: y = −x² + 4x (a = −1 < 0).
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6))
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for ax in (a1, a2):
    eksenler(ax, x=(-2.6, 5.4), y=(-5.2, 5.2))
    ax.set_xticks(range(-2, 6)); ax.set_yticks(range(-5, 6)); ax.set_xticklabels([]); ax.set_yticklabels([])
xs = np.linspace(-1.9, 3.9, 200); a1.plot(xs, xs**2 - 2*xs - 3, color=MAVI)
a1.text(5.3, -3.2, "a > 0\nkollar yukarı", color=MAVI, fontsize=12, va="top", ha="right", bbox=kutu)
xs = np.linspace(-0.95, 4.95, 200); a2.plot(xs, -xs**2 + 4*xs, color=YESIL)
a2.text(-2.5, 4.9, "a < 0\nkollar aşağı", color=YESIL, fontsize=12, va="top", ha="left", bbox=kutu)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
