import sys; sys.path.insert(0, "tools")
from cizim import *
fig, ax = sekil(6.2, 3.2); ax.set_aspect("equal")
ax.add_patch(patches.Rectangle((0, 0), 18, 6, facecolor=MAVI_ACIK, edgecolor=SOLUK, lw=1.2))
ax.add_patch(patches.Rectangle((9.3, 0), 8.7, 6, facecolor="#f2f6fd", edgecolor="none"))
ax.plot([9.3, 9.3], [0, 6], "--", color=YAZI, lw=1.4)
for x in (0.3, 3.3, 6.3, 9.3):
    ax.plot([x, x], [0.4, 5.6], color=MAVI, lw=3)
for x in (9.3, 11.3, 13.3, 15.3, 17.3):
    ax.plot([x, x], [0.4, 5.6], color=MAVI, lw=3)
ax.text(4.8, 6.4, "Derin bölge", ha="center", fontsize=12)
ax.text(13.7, 6.4, "Sığ bölge", ha="center", fontsize=12)
ax.set_xlim(-0.3, 18.3); ax.set_ylim(-0.2, 7.2)
ax.set_yticks([]); 
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position(("data", -0.2))
ax.set_xticks(np.arange(0.3, 18.31, 1)); ax.set_xticklabels([str(i) for i in range(0, 19)], fontsize=9)
ax.set_xlabel("cm (kaynaktan uzaklık)", fontsize=11)
kaydet(fig, __file__)
