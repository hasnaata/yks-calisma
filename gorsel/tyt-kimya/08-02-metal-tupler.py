import sys; sys.path.insert(0, "tools")
from cizim import *

# Dört metal, HCl ve NaOH çözeltilerinde: H2 kabarcığı çıkan tüpler.
rng = np.random.default_rng(3)
metaller = ["Mg", "Zn", "Cu", "Au"]
gaz = {("HCl", "Mg"): True, ("HCl", "Zn"): True, ("NaOH", "Zn"): True}

def tup(ax, x0, y0, metal, kabarcik):
    ax.add_patch(patches.FancyBboxPatch((x0 + 0.06, y0 + 0.06), 0.68, 1.2, boxstyle="round,pad=0,rounding_size=0.3", color=MAVI_ACIK, zorder=1))
    ax.add_patch(patches.FancyBboxPatch((x0, y0), 0.8, 1.7, boxstyle="round,pad=0,rounding_size=0.36", fc="none", ec=SOLUK, lw=2, zorder=3))
    ax.add_patch(patches.Rectangle((x0 + 0.25, y0 + 0.12), 0.3, 0.28, color="#8f8f8f" if metal != "Au" else "#d4a017",
                                   ec=YAZI if metal != "Cu" else "#b06a2c", zorder=4))
    if metal == "Cu": ax.patches[-1].set_facecolor("#c27a3a")
    if kabarcik:
        for _ in range(9):
            bx, by = x0 + 0.2 + 0.4 * rng.random(), y0 + 0.5 + 0.7 * rng.random()
            ax.add_patch(patches.Circle((bx, by), 0.045, fc="white", ec=MAVI, lw=1, zorder=5))
    ax.text(x0 + 0.4, y0 - 0.15, metal, ha="center", va="top", fontsize=13, fontweight="bold")

fig, ax = sekil(6, 5.4)
ax.set_aspect("equal"); ax.axis("off")
for r, (cozelti, y0) in enumerate([("HCl", 2.6), ("NaOH", -0.6)]):
    ax.text(-0.2, y0 + 0.85, cozelti + "\n(suda)", ha="right", va="center", fontsize=13, fontweight="bold",
            color=KIRMIZI if cozelti == "HCl" else MAVI)
    for i, m in enumerate(metaller):
        k = gaz.get((cozelti, m), False)
        tup(ax, 0.2 + 1.25 * i, y0, m, k)
        ax.text(0.6 + 1.25 * i, y0 + 1.85, "H$_2$ çıkar" if k else "gaz yok", ha="center", va="bottom",
                fontsize=10.5, color=YESIL if k else SOLUK, fontweight="bold" if k else "normal")
ax.set_xlim(-1.6, 5.2); ax.set_ylim(-1.2, 4.8)
kaydet(fig, __file__)
