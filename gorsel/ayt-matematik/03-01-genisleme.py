import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = 4 − x². Sol: 2f(x) = 8 − 2x², (1/2)f(x) = 2 − x²/2 (kökler ±2 sabit).
# Sağ: f(2x) = 4 − 4x² (kökler ±1), f(x/2) = 4 − x²/4 (kökler ±4); f(0) = 4 sabit.
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.7))
for ax in (a1, a2):
    eksenler(ax, x=(-4.8, 4.8), y=(-1.4, 8.8))
    ax.set_xticks(range(-4, 5)); ax.set_yticks(range(-1, 9)); ax.set_yticklabels([])
    ax.set_xticklabels(["−4", "", "−2", "", "", "", "2", "", "4"]); ax.tick_params(axis="x", pad=9)
x = np.linspace(-2.15, 2.15, 200)
a1.plot(x, 4 - x**2, color=MAVI); a1.plot(x, 8 - 2 * x**2, color=KIRMIZI); a1.plot(x, 2 - x**2 / 2, color=YESIL)
nokta(a1, -2, 0, renk=YAZI); nokta(a1, 2, 0, renk=YAZI)
a1.text(0.25, 8.1, "2·f(x)", color=KIRMIZI, fontsize=11.5); a1.text(1.0, 4.2, "f(x)", color=MAVI, fontsize=11.5)
a1.text(-4.6, 2.6, "½·f(x)", color=YESIL, fontsize=11.5)
a1.set_title("Dikey: kökler yerinde", fontsize=11, pad=16)
x1 = np.linspace(-1.2, 1.2, 200); x2 = np.linspace(-4.4, 4.4, 200); x0 = np.linspace(-2.15, 2.15, 200)
a2.plot(x0, 4 - x0**2, color=MAVI); a2.plot(x1, 4 - 4 * x1**2, color=KIRMIZI); a2.plot(x2, 4 - x2**2 / 4, color=YESIL)
nokta(a2, 0, 4, renk=YAZI)
a2.text(-2.2, 6.0, "f(2x)", color=KIRMIZI, fontsize=11.5); a2.text(2.75, 2.9, "f(x/2)", color=YESIL, fontsize=11.5)
a2.text(1.0, 4.6, "f(x)", color=MAVI, fontsize=11.5)
a2.set_title("Yatay: f(0) yerinde", fontsize=11, pad=16)
fig.tight_layout(w_pad=1.2)
kaydet(fig, __file__)
