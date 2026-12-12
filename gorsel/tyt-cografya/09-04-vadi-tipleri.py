import sys; sys.path.insert(0, "tools")
from cizim import *

# Dört vadi tipinin enine kesiti (şematik).
kesit = {
    "Kertik vadi": [(0, 4), (1.6, 3.8), (3, 0.6), (4.4, 3.8), (6, 4)],
    "Kanyon vadi": [(0, 4), (1.6, 4), (1.7, 2.9), (2.3, 2.9), (2.4, 1.8), (2.6, 0.6), (3.4, 0.6), (3.6, 1.8), (3.7, 2.9), (4.3, 2.9), (4.4, 4), (6, 4)],
    "Geniş tabanlı vadi": [(0, 3.2), (1.0, 2.6), (1.7, 0.9), (4.3, 0.9), (5.0, 2.6), (6, 3.2)],
    "Asimetrik vadi": [(0, 4), (1.2, 3.7), (2.2, 0.6), (2.9, 0.6), (6, 2.6)],
}
su = {"Kertik vadi": (2.85, 3.15, 0.85), "Kanyon vadi": (2.6, 3.4, 0.85),
      "Geniş tabanlı vadi": (2.6, 3.4, 1.12), "Asimetrik vadi": (2.2, 2.9, 0.85)}
fig, axs = plt.subplots(2, 2, figsize=(6.4, 4.6))
for ax, (ad, p) in zip(axs.flat, kesit.items()):
    ax.set_aspect("equal"); ax.axis("off")
    xs, ys = zip(*p)
    ax.fill(list(xs) + [6, 0], list(ys) + [-0.2, -0.2], color=SARI_ACIK, zorder=1)
    ax.plot(xs, ys, color=SARI, lw=2, zorder=3)
    a, b, h = su[ad]
    ax.fill_between([a, b], [h - 0.25] * 2, [h] * 2, color="#3f7fd0", zorder=2)
    ax.set_title(ad, fontsize=13, weight="bold", pad=4)
    ax.set_xlim(-0.1, 6.1); ax.set_ylim(-0.2, 4.4)
axs[1, 1].text(0.3, 2.3, "dik", fontsize=11, color=SOLUK)
axs[1, 1].text(4.4, 0.9, "yatık", fontsize=11, color=SOLUK)
axs[0, 0].text(3.6, 1.0, "tabansız", fontsize=11, color=SOLUK)
fig.tight_layout(h_pad=1.2, w_pad=1.5)
kaydet(fig, __file__)
