import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: tepe noktasında yatay teğet, ekstremum var. Sağ: (x − 2)³ benzeri, yatay teğet var ama ekstremum yok.
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.2))
for ax in (a1, a2):
    eksenler(ax, x=(-0.8, 4.4), y=(-0.8, 4.4), izgara=False); ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(0.2, 3.8, 200); a1.plot(xs, 3.2 - 0.75 * (xs - 2)**2, color=MAVI)
a1.plot([0.9, 3.1], [3.2, 3.2], "--", color=SARI, lw=1.8); nokta(a1, 2, 3.2, renk=MAVI)
a1.plot([2, 2], [0, 3.2], ":", color=SOLUK, lw=1); a1.text(2, -0.15, "x₀", ha="center", va="top", fontsize=12)
a1.text(2, 3.55, "f′(x₀) = 0", ha="center", fontsize=11.5, color=SARI)
a1.set_title("Ekstremum var", color=YESIL, fontsize=12.5, pad=2)
xs = np.linspace(0.3, 3.7, 200); a2.plot(xs, 2 + 0.45 * (xs - 2)**3, color=MAVI)
a2.plot([0.9, 3.1], [2, 2], "--", color=SARI, lw=1.8); nokta(a2, 2, 2, renk=MAVI)
a2.plot([2, 2], [0, 2], ":", color=SOLUK, lw=1); a2.text(2, -0.15, "x₀", ha="center", va="top", fontsize=12)
a2.text(1.0, 2.35, "f′(x₀) = 0", ha="center", fontsize=11.5, color=SARI)
a2.set_title("Ekstremum yok", color=KIRMIZI, fontsize=12.5, pad=2)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
