import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: çift f(x) = x² − 2, P(1,5; 0,25) ve P'(−1,5; 0,25) y eksenine göre simetrik.
# Sağ: tek g(x) = (x³ − 4x)/2, Q(2,5; 2,8125) ve Q'(−2,5; −2,8125) orijine göre simetrik.
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6))
for ax in (a1, a2):
    eksenler(ax, x=(-3.2, 3.2), y=(-3.4, 3.4)); ax.set_aspect("equal")
    ax.set_xticks(range(-3, 4)); ax.set_yticks(range(-3, 4)); ax.set_xticklabels([]); ax.set_yticklabels([])
xs = np.linspace(-2.25, 2.25, 200); a1.plot(xs, xs**2 - 2, color=MAVI)
a = 1.5; b = a**2 - 2
a1.plot([-a, a], [b, b], "--", color=SARI, lw=1.4)
nokta(a1, a, b, "(a, b)", dx=0.15, dy=-0.55, renk=MAVI); nokta(a1, -a, b, "(−a, b)", dx=-1.55, dy=-0.55, renk=MAVI)
a1.set_title("Çift: y eksenine göre simetrik", fontsize=11.5, pad=16)
xs = np.linspace(-2.9, 2.9, 200); a2.plot(xs, (xs**3 - 4 * xs) / 2, color=YESIL)
q = 2.5; r = (q**3 - 4 * q) / 2
a2.plot([-q, q], [-r, r], "--", color=SARI, lw=1.4)
nokta(a2, q, r, "(a, b)", dx=-1.45, dy=0.05, renk=YESIL); nokta(a2, -q, -r, "(−a, −b)", dx=0.2, dy=-0.15, renk=YESIL)
a2.set_title("Tek: orijine göre simetrik", fontsize=11.5, pad=16)
fig.tight_layout(w_pad=1.5)
kaydet(fig, __file__)
