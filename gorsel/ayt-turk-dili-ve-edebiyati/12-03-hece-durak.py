import sys; sys.path.insert(0, "tools")
from cizim import *

# Kemalettin Kamu'nun ünlü dizesi hece hece: 7 + 7 = 14'lü hece ölçüsü, ortada durak
heceler = ["Ben", "gur", "bet", "te", "de", "ği", "lim", "gur", "bet", "be", "nim", "i", "çim", "de"]
fig, ax = sekil(6.4, 2.3)
ax.set_xlim(-0.2, 15.0); ax.set_ylim(-1.6, 1.5); ax.axis("off")

for i, h in enumerate(heceler):
    x = i + (0.8 if i >= 7 else 0)
    renk, dolgu = (MAVI, MAVI_ACIK) if i < 7 else (YESIL, YESIL_ACIK)
    ax.add_patch(patches.FancyBboxPatch((x + 0.05, 0), 0.9, 0.9, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor=dolgu, edgecolor=renk, lw=1.2))
    ax.text(x + 0.5, 0.45, h, ha="center", va="center", fontsize=9.5, color=renk)
    ax.text(x + 0.5, -0.25, str(i + 1 if i < 7 else i - 6), ha="center", va="top", fontsize=9, color=SOLUK)

ax.plot([7.4, 7.4], [-0.1, 1.15], color=KIRMIZI, lw=2.2)
ax.text(7.4, 1.25, "durak", ha="center", va="bottom", fontsize=11, color=KIRMIZI, fontweight="bold")
ax.text(3.5, -0.85, "7 hece", ha="center", va="top", fontsize=12, color=MAVI, fontweight="bold")
ax.text(11.3, -0.85, "7 hece", ha="center", va="top", fontsize=12, color=YESIL, fontweight="bold")
kaydet(fig, __file__)
