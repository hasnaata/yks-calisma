import sys; sys.path.insert(0, "tools")
from cizim import *

# Δ < 0: x² − 2x + 3;  Δ = 0: x² − 4x + 4;  Δ > 0: x² − 2x − 3
fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.9))
veriler = [("Δ < 0", "kesmez", lambda x: x**2 - 2*x + 3, (-0.7, 2.7)),
           ("Δ = 0", "teğet", lambda x: x**2 - 4*x + 4, (-0.2, 4.2)),
           ("Δ > 0", "iki noktada keser", lambda x: x**2 - 2*x - 3, (-2.0, 4.0))]
for ax, (bas, alt, f, (a, b)) in zip(axs, veriler):
    eksenler(ax, x=(-2.4, 4.6), y=(-4.6, 6.5), izgara=False)
    ax.set_xticks([]); ax.set_yticks([])
    xs = np.linspace(a, b, 200); ax.plot(xs, f(xs), color=MAVI)
    ax.set_title(bas + "\n" + alt, fontsize=12, color=YAZI, pad=24)
nokta(axs[1], 2, 0, renk=KIRMIZI)
nokta(axs[2], -1, 0, renk=KIRMIZI); nokta(axs[2], 3, 0, renk=KIRMIZI)
fig.tight_layout(w_pad=1.2)
kaydet(fig, __file__)
