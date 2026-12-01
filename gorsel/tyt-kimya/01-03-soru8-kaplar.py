import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: üç kapta tanecik modelleri (I: O2, II: CO, III: H2 + O2)
fig, axs = plt.subplots(1, 3, figsize=(6.0, 2.9))
R = 0.22

def atom(ax, x, y, renk, kenar, r=R, z=3):
    ax.add_patch(patches.Circle((x, y), r, facecolor=renk, edgecolor=kenar, lw=1.2, zorder=z))
def o2(ax, x, y):
    atom(ax, x - 0.17, y, KIRMIZI_ACIK, KIRMIZI); atom(ax, x + 0.17, y, KIRMIZI_ACIK, KIRMIZI)
def co(ax, x, y):
    atom(ax, x - 0.17, y, "#d9d9d9", YAZI); atom(ax, x + 0.17, y, KIRMIZI_ACIK, KIRMIZI, z=4)
def h2(ax, x, y):
    atom(ax, x - 0.12, y, "white", SOLUK, r=0.15); atom(ax, x + 0.12, y, "white", SOLUK, r=0.15)

yer = [(0.7, 2.5), (1.8, 2.7), (1.2, 1.7), (2.3, 1.6), (0.6, 0.8), (1.7, 0.7)]
kaplar = [("I", [o2] * 6), ("II", [co] * 6), ("III", [h2, o2, h2, o2, h2, h2])]
for ax, (ad, ciz) in zip(axs, kaplar):
    ax.set_xlim(0, 3); ax.set_ylim(0, 3.8); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Rectangle((0.1, 0.15), 2.8, 3.0, facecolor="none", edgecolor=SOLUK, lw=1.4))
    for f, (x, y) in zip(ciz, yer): f(ax, x + 0.05, y + 0.05)
    ax.text(1.5, 3.5, ad, ha="center", fontsize=14, fontweight="bold")
# açıklama: kaptaki atomlarla aynı renk ve kenarda çizilmiş daireler
for x, dolgu, kenar, ad in [(0.10, "#d9d9d9", YAZI, "C atomu"), (0.40, KIRMIZI_ACIK, KIRMIZI, "O atomu"), (0.70, "white", SOLUK, "H atomu")]:
    fig.patches.append(patches.Ellipse((x, -0.005), 0.022, 0.022 * 6.0 / 2.9, transform=fig.transFigure,
                                       facecolor=dolgu, edgecolor=kenar, lw=1.2, figure=fig))
    fig.text(x + 0.02, -0.02, ad, ha="left", fontsize=11, color=YAZI)
fig.tight_layout(w_pad=0.5)
kaydet(fig, __file__)
