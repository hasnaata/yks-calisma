import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: f(x) = x² + x + 1/2, Δ = −1. Orijinden teğetler y = (1 ± √2)x; eğimler çarpımı −1.
# Sağ: g(x) = x² − 3x + 2 = (x − 1)(x − 2), Δ = 1. Köklerdeki teğetler y = −(x − 1) ve y = x − 2.
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6))
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
eksenler(a1, x=(-2.2, 1.8), y=(-1.6, 3.0), izgara=False); a1.set_aspect("equal")
a1.set_xticks([]); a1.set_yticks([])
xs = np.linspace(-1.9, 1.1, 200); a1.plot(xs, xs**2 + xs + 0.5, color=MAVI)
m1, m2 = 1 + 2**0.5, 1 - 2**0.5
for m, x0 in ((m1, 1 / 2**0.5), (m2, -1 / 2**0.5)):
    ls = np.linspace(-1.4, 1.2, 50) if m > 0 else np.linspace(-2.1, 1.5, 50)
    ls = ls[(m * ls > -1.6) & (m * ls < 3.0)]
    a1.plot(ls, m * ls, color=KIRMIZI, lw=1.6)
    nokta(a1, x0, m * x0, renk=YESIL)
nokta(a1, 0, 0, renk=KIRMIZI)
a1.text(0.15, -0.35, "O", fontsize=12, color=KIRMIZI)
a1.set_title("Orijinden teğetler\nΔ = −1", fontsize=12, pad=16)
eksenler(a2, x=(-0.4, 3.4), y=(-1.6, 3.0), izgara=False); a2.set_aspect("equal")
a2.set_xticks([]); a2.set_yticks([])
xs = np.linspace(-0.15, 3.15, 200); a2.plot(xs, xs**2 - 3 * xs + 2, color=MAVI)
ls = np.linspace(-0.3, 2.5, 50); a2.plot(ls, -(ls - 1), color=KIRMIZI, lw=1.6)
ls = np.linspace(0.5, 3.3, 50); a2.plot(ls, ls - 2, color=KIRMIZI, lw=1.6)
nokta(a2, 1, 0, renk=YESIL); nokta(a2, 2, 0, renk=YESIL)
a2.text(0.95, 0.3, "1", fontsize=12, ha="right"); a2.text(2.05, 0.3, "2", fontsize=12)
a2.set_title("Köklerden teğetler\nΔ = 1", fontsize=12, pad=16)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
