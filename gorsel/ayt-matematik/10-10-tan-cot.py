import sys; sys.path.insert(0, "tools")
from cizim import *

fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6))
lim = 3.4
for ax in (a1, a2):
    eksenler(ax, x=(-3 * np.pi / 2 - 0.3, 3 * np.pi / 2 + 0.5), y=(-lim, lim))
    ticks = [-np.pi, -np.pi / 2, np.pi / 2, np.pi]
    ax.set_xticks(ticks); ax.set_xticklabels([])
    ax.set_yticks([-1, 1]); ax.set_yticklabels([])
    # Eğriler eksenleri tam bu değerlerde kestiği için etiketler çizim alanının dışına (alt ve sol kenara) yazılır.
    for t, ad in zip(ticks, ["−π", "−π/2", "π/2", "π"]):
        ax.text(t, -0.03, ad, transform=ax.get_xaxis_transform(), ha="center", va="top", color=SOLUK, fontsize=9)
    for t, ad in ((1, "1"), (-1, "−1")):
        ax.text(-0.02, t, ad, transform=ax.get_yaxis_transform(), ha="right", va="center", color=SOLUK, fontsize=9)
# tan
for k in (-1, 0, 1):
    xs = np.linspace(k * np.pi - np.pi / 2 + 0.06, k * np.pi + np.pi / 2 - 0.06, 400)
    xs = xs[(xs > -3 * np.pi / 2 - 0.3) & (xs < 3 * np.pi / 2 + 0.3)]
    a1.plot(xs, np.tan(xs), color=MAVI)
for k in (-2, -1, 0, 1):
    a1.axvline(k * np.pi + np.pi / 2, color=KIRMIZI, lw=1, ls="--")
a1.set_title("y = tan x", loc="left", color=MAVI, fontsize=12)
# cot
for k in (-2, -1, 0, 1):
    xs = np.linspace(k * np.pi + 0.06, (k + 1) * np.pi - 0.06, 400)
    xs = xs[(xs > -3 * np.pi / 2 - 0.3) & (xs < 3 * np.pi / 2 + 0.3)]
    a2.plot(xs, 1 / np.tan(xs), color=YESIL)
for k in (-1, 1):
    a2.axvline(k * np.pi, color=KIRMIZI, lw=1, ls="--")
a2.set_title("y = cot x", loc="left", color=YESIL, fontsize=12)
fig.tight_layout(w_pad=1.5)
kaydet(fig, __file__)
