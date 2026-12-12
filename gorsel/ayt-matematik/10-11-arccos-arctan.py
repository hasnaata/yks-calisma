import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda y = arccos x (tanım −1 ile 1 arası, görüntü 0 ile π arası),
# sağda y = arctan x (tanım R, görüntü −π/2 ile π/2 arası, yatay asimptotlar).
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.6), gridspec_kw={"width_ratios": [1, 1.7]})
eksenler(a1, x=(-1.5, 1.6), y=(-0.5, 3.7), izgara=False)
u = np.linspace(-1, 1, 300)
a1.plot(u, np.arccos(u), color=YESIL, lw=2.6)
nokta(a1, -1, np.pi, renk=YESIL); nokta(a1, 1, 0, renk=YESIL); nokta(a1, 0, np.pi / 2, renk=YESIL)
a1.set_xticks([-1, 1]); a1.set_xticklabels(["−1", "1"], fontsize=11)
a1.set_yticks([np.pi / 2, np.pi]); a1.set_yticklabels(["π/2", "π"], fontsize=11)
a1.text(0.2, 3.0, "y = arccos x", color=YESIL, fontsize=12, ha="left")
eksenler(a2, x=(-5.2, 5.4), y=(-2.4, 2.6), izgara=False)
v = np.linspace(-5, 5, 400)
a2.plot(v, np.arctan(v), color=MAVI, lw=2.6)
for s in (1, -1):
    a2.plot([-5, 5], [s * np.pi / 2, s * np.pi / 2], color=KIRMIZI, lw=1.2, ls="--")
nokta(a2, 1, np.pi / 4, renk=MAVI); a2.text(1.15, np.pi / 4 - 0.45, "(1, π/4)", color=MAVI, fontsize=10.5)
a2.set_xticks([-4, -2, 2, 4]); a2.set_xticklabels(["−4", "−2", "2", "4"], fontsize=10)
a2.set_yticks([])
a2.text(5.1, np.pi / 2 + 0.12, "y = π/2", color=KIRMIZI, fontsize=11, ha="right", va="bottom")
a2.text(-5.1, -np.pi / 2 - 0.12, "y = −π/2", color=KIRMIZI, fontsize=11, ha="left", va="top")
a2.text(-4.9, 0.9, "y = arctan x", color=MAVI, fontsize=12, ha="left")
fig.subplots_adjust(wspace=0.35)
kaydet(fig, __file__)
