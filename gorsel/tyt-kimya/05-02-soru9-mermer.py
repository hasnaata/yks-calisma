import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: iki beherde eşit kütlede mermer parçası; I: saf su, II: içinden SO3 gazı geçirilmiş su
fig, ax = sekil(5.6, 3.6)
ax.set_xlim(0, 10); ax.set_ylim(-1.4, 5.2); ax.axis("off"); ax.set_aspect("equal")
rng = np.random.default_rng(3)
for x0, ad, alt in ((1.0, "I", "Saf su"), (6.0, "II", "$\\mathrm{SO_3}$ gazı\ngeçirilmiş su")):
    ax.add_patch(patches.Rectangle((x0, 0.0), 3.0, 2.8, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([x0, x0, x0 + 3, x0 + 3], [4.0, 0, 0, 4.0], color=SOLUK, lw=2)
    ax.plot([x0, x0 + 3], [2.8, 2.8], color=MAVI, lw=1)
    ax.add_patch(patches.Polygon([[x0 + 1.0, 0.05], [x0 + 2.0, 0.05], [x0 + 1.85, 0.7], [x0 + 1.25, 0.8]],
                                 facecolor="white", edgecolor=SOLUK, lw=1.4))
    ax.text(x0 + 1.5, 4.4, ad, ha="center", fontsize=14, fontweight="bold")
    ax.text(x0 + 1.5, -0.25, alt, ha="center", va="top", fontsize=11)
# II. kapta gaz kabarcıkları
for _ in range(9):
    bx, by = 7.0 + rng.uniform(0, 1.0), 1.0 + rng.uniform(0, 1.6)
    ax.add_patch(patches.Circle((bx, by), 0.09, facecolor="white", edgecolor=MAVI, lw=1))
ax.text(5.0, 0.4, "mermer", ha="center", fontsize=10.5, color=SOLUK)
ax.annotate("", xy=(2.95, 0.4), xytext=(4.35, 0.45), arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.annotate("", xy=(7.05, 0.4), xytext=(5.65, 0.45), arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
kaydet(fig, __file__)
