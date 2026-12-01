import sys; sys.path.insert(0, "tools")
from cizim import *

# Klor izotopları: Cl-35 (%75), Cl-37 (%25); ortalama atom kütlesi 35,5 akb
fig, ax = sekil(5.6, 3.8)
ax.bar([35, 37], [75, 25], width=0.7, color=[MAVI_ACIK, YESIL_ACIK], edgecolor=[MAVI, YESIL], lw=1.8)
ax.text(35, 77, "%75", ha="center", fontsize=13, color=MAVI, fontweight="bold")
ax.text(37, 27, "%25", ha="center", fontsize=13, color=YESIL, fontweight="bold")
ax.axvline(35.5, color=KIRMIZI, ls="--", lw=1.8)
ax.text(35.62, 55, "ortalama\n35,5 akb", color=KIRMIZI, fontsize=12, ha="left")
ax.set_xlim(33.8, 38.2); ax.set_ylim(0, 88)
ax.set_xticks([34, 35, 36, 37, 38]); ax.set_yticks([0, 25, 50, 75])
ax.set_xlabel("Atom kütlesi (akb)"); ax.set_ylabel("Doğada bulunma (%)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
