import sys; sys.path.insert(0, "tools")
from cizim import *

# Sürtünmesiz ray: K (h), L (2h, tepe), M (h, iniş), N (yer).
fig, ax = sekil(6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
h = 1.2
xa = np.linspace(0, 1.2, 30); ya = np.full_like(xa, h)
xb = np.linspace(1.2, 3.4, 100); yb = h + (h / 2) * (1 - np.cos(np.pi * (xb - 1.2) / 2.2))
xc = np.linspace(3.4, 7.0, 150); yc = h * (1 + np.cos(np.pi * (xc - 3.4) / 3.6))
xd = np.linspace(7.0, 8.6, 30); yd = np.zeros_like(xd)
x = np.concatenate([xa, xb, xc, xd]); y = np.concatenate([ya, yb, yc, yd])
ax.fill_between(x, y, 0, color=CIZGI, alpha=0.35, lw=0)
ax.plot(x, y, color=YAZI, lw=2.2)
ax.plot([-0.9, 8.8], [0, 0], color=SOLUK, lw=1.4)
xm = 3.4 + 3.6 / 2
for ad, px, py in (("K", 0.6, h), ("L", 3.4, 2 * h), ("M", xm, h), ("N", 7.9, 0)):
    nokta(ax, px, py, "", renk=MAVI)
    ax.text(px + (0.25 if ad == "M" else 0), py + 0.22, ad, ha="left" if ad == "M" else "center", fontsize=13)
ax.annotate("", xy=(1.6, h + 0.3), xytext=(0.9, h + 0.3), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=1.5))
ax.text(1.15, h + 0.45, "$v$", fontsize=12, color=YESIL)
ax.plot([-0.4, 3.4], [2 * h, 2 * h], ls=":", color=SOLUK, lw=1)
ax.plot([-0.4, 0], [h, h], ls=":", color=SOLUK, lw=1)
ax.plot([0, 0], [0, h], color=YAZI, lw=2.2)
ax.annotate("", xy=(-0.4, h), xytext=(-0.4, 0), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.2))
ax.text(-0.5, h / 2, "$h$", ha="right", va="center", fontsize=12, color=SARI)
ax.annotate("", xy=(-0.4, 2 * h), xytext=(-0.4, h), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.2))
ax.text(-0.5, 1.5 * h, "$h$", ha="right", va="center", fontsize=12, color=SARI)
ax.set_xlim(-1.1, 9.0); ax.set_ylim(-0.3, 2.9)
kaydet(fig, __file__)
