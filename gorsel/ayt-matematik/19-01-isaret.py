import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x³ − 3x² − 9x + 5, f'(x) = 3(x + 1)(x − 3). f(−1) = 10, f(3) = −22.
f = lambda t: t**3 - 3 * t**2 - 9 * t + 5
fig, (ax, at) = plt.subplots(2, 1, figsize=(6.0, 5.0), gridspec_kw=dict(height_ratios=[3.3, 1.2]), sharex=True)
eksenler(ax, x=(-3.2, 5.6), y=(-26, 15), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-2.75, 5.1, 300); ax.plot(xs, f(xs), color=MAVI)
for x0, y0, s, dy in ((-1, 10, "(−1, 10)", 1.8), (3, -22, "(3, −22)", -3.6)):
    ax.plot([x0, x0], [0, y0], "--", color=SOLUK, lw=1)
    nokta(ax, x0, y0, renk=MAVI)
    ax.text(x0, y0 + dy, s, ha="center", va="center", fontsize=12, color=MAVI)
ax.text(-1.0, -1.2, "−1", ha="center", va="top", fontsize=12)
ax.text(3.0, 1.0, "3", ha="center", va="bottom", fontsize=12)
ax.text(3.9, 12, "y = f(x)", color=MAVI, fontsize=13)
# işaret tablosu
at.set_xlim(-3.2, 5.6); at.set_ylim(0, 3); at.axis("off")
at.plot([-3.1, 5.5], [2, 2], color=SOLUK, lw=1); at.plot([-3.1, 5.5], [1, 1], color=SOLUK, lw=1)
at.text(-3.1, 2.45, "x", fontsize=12, va="center")
for x0, s in ((-1, "−1"), (3, "3")):
    at.text(x0, 2.45, s, ha="center", va="center", fontsize=12)
    at.plot([x0, x0], [0.1, 2], color=SOLUK, lw=1, ls=":")
    at.text(x0, 1.5, "0", ha="center", va="center", fontsize=12)
at.text(-3.1, 1.5, "f′(x)", fontsize=12, va="center")
at.text(-3.1, 0.5, "f(x)", fontsize=12, va="center")
for xm, isr, ok, renk in ((-2.0, "+", "↗", YESIL), (1.0, "−", "↘", KIRMIZI), (4.3, "+", "↗", YESIL)):
    at.text(xm, 1.5, isr, ha="center", va="center", fontsize=17, color=renk, fontweight="bold")
    at.text(xm, 0.5, ok, ha="center", va="center", fontsize=17, color=renk)
fig.tight_layout(h_pad=0.3)
kaydet(fig, __file__)
