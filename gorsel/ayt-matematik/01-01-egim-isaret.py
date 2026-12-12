import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: y = x + 1, α = 45°, m = 1 > 0.  Sağ: y = −x + 2, α = 135°, m = −1 < 0.
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for ax in (a1, a2):
    eksenler(ax, x=(-2.6, 3.6), y=(-1.2, 4.2)); ax.set_aspect("equal")
    ax.set_xticks(range(-2, 4)); ax.set_yticks(range(-1, 5)); ax.set_xticklabels([]); ax.set_yticklabels([])
xs = np.array([-2.4, 3.0]); a1.plot(xs, xs + 1, color=MAVI)
aci(a1, (-1, 0), (1, 0), (0, 1), r=0.7, ad="α", renk=KIRMIZI)
a1.text(-2.5, 3.7, "α dar açı\nm > 0", color=YAZI, fontsize=12, va="top", bbox=kutu)
xs = np.array([-1.8, 3.3]); a2.plot(xs, -xs + 2, color=YESIL)
aci(a2, (2, 0), (3, 0), (1, 1), r=0.55, ad="α", renk=KIRMIZI)
a2.plot([2, 3.4], [0, 0], color=KIRMIZI, lw=1.4)
a2.text(3.55, 3.7, "α geniş açı\nm < 0", color=YAZI, fontsize=12, va="top", ha="right", bbox=kutu)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
