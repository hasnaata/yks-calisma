import sys; sys.path.insert(0, "tools")
from cizim import *

# Sabit debili muslukla doldurulan üç kap ve tabandaki sıvı basıncının zamanla değişimi.
fig, axs = plt.subplots(2, 3, figsize=(6.4, 4.4), gridspec_kw={"height_ratios": [1, 1.05], "hspace": 0.35, "wspace": 0.45})
ust = axs[0]; alt = axs[1]
b, H = 1.4, 1.6
for ax, egim, ad in zip(ust, (0.0, 0.45, -0.22), ("Düz", "Genişleyen", "Daralan")):
    ax.set_aspect("equal"); ax.axis("off")
    sol = lambda y, e=egim: -e * y; sag = lambda y, e=egim: b + e * y
    hs = 0.9
    ax.add_patch(patches.Polygon([(sol(0), 0), (sag(0), 0), (sag(hs), hs), (sol(hs), hs)], facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([sol(H), sol(0), sag(0), sag(H)], [H, 0, 0, H], color=YAZI, lw=2)
    ax.plot([b / 2, b / 2], [hs, H + 0.35], color=MAVI, lw=2.5)
    ax.text(b / 2, -0.25, ad, ha="center", va="top", fontsize=12)
    ax.set_xlim(-0.85, 2.25); ax.set_ylim(-0.7, H + 0.45)
t = np.linspace(0, 1, 100)
egriler = (t, np.sqrt(t), t ** 2)
for ax, y in zip(alt, egriler):
    ax.plot(t, y, color=MAVI)
    ax.set_xlim(0, 1.08); ax.set_ylim(0, 1.12); ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_xlabel("Zaman", fontsize=11); ax.set_ylabel("Basınç", fontsize=11)
kaydet(fig, __file__)
