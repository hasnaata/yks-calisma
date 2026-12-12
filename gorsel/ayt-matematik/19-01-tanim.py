import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç küçük grafik: artan, azalan, sabit. Her birinde x1 < x2 ve görüntüleri.
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9))
egriler = (
    ("Artan", lambda t: 0.5 + 0.35 * t + 0.08 * t**2, MAVI, "f(x₁) < f(x₂)"),
    ("Azalan", lambda t: 3.6 - 0.25 * t - 0.12 * t**2, YESIL, "f(x₁) > f(x₂)"),
    ("Sabit", lambda t: 2.0 + 0 * t, SARI, "f(x₁) = f(x₂)"),
)
for ax, (ad, f, renk, yazi) in zip(axs, egriler):
    eksenler(ax, x=(-0.4, 4.6), y=(-0.9, 4.6), izgara=False)
    ax.set_xticks([]); ax.set_yticks([])
    xs = np.linspace(0.4, 4.2, 200); ax.plot(xs, f(xs), color=renk)
    for xp, s in ((1.3, "x₁"), (3.2, "x₂")):
        yp = float(f(np.array(xp)))
        ax.plot([xp, xp], [0, yp], "--", color=SOLUK, lw=1)
        ax.plot([0, xp], [yp, yp], ":", color=SOLUK, lw=1)
        nokta(ax, xp, yp, renk=renk)
        ax.text(xp, -0.2, s, ha="center", va="top", fontsize=12)
    ax.set_title(ad, color=renk, fontsize=13, pad=4)
    ax.text(2.3, 4.45, yazi, ha="center", va="top", fontsize=10.5, color=YAZI)
fig.tight_layout(w_pad=1.2)
kaydet(fig, __file__)
