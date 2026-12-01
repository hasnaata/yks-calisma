import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 6: hava borusu solda dar, sağda geniş; X kolu dar bölümün, Y kolu geniş bölümün altında. Hava durgun.
fig, ax = sekil(4.6, 3.6); ax.set_aspect("equal"); ax.axis("off")
xs = [0, 1.8, 2.4, 4.6]; ust = [0.75, 0.75, 1.0, 1.0]; alt = [0.25, 0.25, 0.0, 0.0]
ax.fill_between(xs, alt, ust, color="#f3f4f6", lw=0)
ax.plot(xs, ust, color=YAZI, lw=1.8); ax.plot(xs, alt, color=YAZI, lw=1.8)
ax.plot([0, 0], [0.25, 0.75], color=YAZI, lw=1.0, ls=":"); ax.plot([4.6, 4.6], [0, 1.0], color=YAZI, lw=1.0, ls=":")
ax.text(4.75, 0.5, "üfleme\nyönü", fontsize=10, va="center", color=KIRMIZI)
ax.annotate("", xy=(3.6, 0.5), xytext=(4.45, 0.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
w, xX, xY, yb, s = 0.26, 0.9, 3.5, -2.6, -1.2
for x, top in ((xX, 0.25), (xY, 0.0)):
    ax.add_patch(patches.Rectangle((x - w / 2, yb), w, s - yb, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([x - w / 2, x - w / 2], [top, yb], color=YAZI, lw=1.5); ax.plot([x + w / 2, x + w / 2], [top, yb], color=YAZI, lw=1.5)
    ax.plot([x - w / 2, x + w / 2], [s, s], color=MAVI, lw=2)
ax.add_patch(patches.Rectangle((xX - w / 2, yb - w), xY - xX + w, w, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([xX - w / 2, xX - w / 2, xY + w / 2, xY + w / 2], [yb, yb - w, yb - w, yb], color=YAZI, lw=1.5)
ax.plot([xX + w / 2, xY - w / 2], [yb, yb], color=YAZI, lw=1.5)
ax.text(xX - w / 2 - 0.12, -1.9, "X", ha="right", fontsize=13, fontweight="bold")
ax.text(xY + w / 2 + 0.12, -1.9, "Y", ha="left", fontsize=13, fontweight="bold")
ax.text(2.2, -1.75, "su", ha="center", fontsize=11, color=MAVI)
ax.set_xlim(-0.3, 5.6); ax.set_ylim(-3.0, 1.2)
kaydet(fig, __file__)
