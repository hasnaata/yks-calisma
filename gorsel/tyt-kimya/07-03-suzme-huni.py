import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda süzme (kumlu su), sağda ayırma hunisi (zeytinyağı–su). Şematik.
fig, ax = sekil(6.4, 4.4)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.2, 13.2); ax.set_ylim(-2.0, 7.4)
K = dict(color=SOLUK, lw=2, zorder=3, solid_capstyle="round")
rng = np.random.default_rng(3)

# --- Süzme: huni + süzgeç kâğıdı + beher ---
hx = 3.0
ax.add_patch(patches.Polygon([(hx - 1.6, 6.2), (hx + 1.6, 6.2), (hx + 0.15, 4.0), (hx - 0.15, 4.0)], closed=True, fc="white", ec=SOLUK, lw=2, zorder=2))
ax.add_patch(patches.Polygon([(hx - 1.35, 6.05), (hx + 1.35, 6.05), (hx, 4.2)], closed=True, fc=YESIL_ACIK, ec=YESIL, lw=1.4, zorder=2.5))
for _ in range(45):  # kâğıtta kalan kum
    y = 4.45 + rng.random() * 0.9; w = (y - 4.2) / 1.85 * 1.35 * 0.8
    ax.add_patch(patches.Circle((hx + (rng.random() * 2 - 1) * w, y), 0.09, fc=SARI, ec="none", zorder=2.7))
ax.plot([hx - 0.15, hx - 0.15], [4.0, 2.6], **K); ax.plot([hx + 0.15, hx + 0.15], [4.0, 2.6], **K)
ax.add_patch(patches.Circle((hx, 2.2), 0.08, fc=MAVI, ec="none", zorder=4))
bx = hx
ax.plot([bx - 1.3, bx - 1.3, bx + 1.3, bx + 1.3], [3.0, 0, 0, 3.0], **K)
ax.add_patch(patches.Rectangle((bx - 1.27, 0.03), 2.54, 1.0, fc=MAVI_ACIK, ec="none", zorder=2))
E = dict(fontsize=11.5, color=YAZI)
ax.text(hx + 1.75, 5.1, "süzgeç kâğıdı:\nkum kalır", ha="left", va="center", fontsize=10.5, color=YESIL, linespacing=1.1)
ax.text(bx + 1.5, 0.6, "süzüntü:\nsu geçer", ha="left", va="center", fontsize=10.5, color=MAVI, linespacing=1.1)
ax.text(hx, -0.35, "Süzme\n(tanecik boyutu farkı)", ha="center", va="top", **E, linespacing=1.15)

# --- Ayırma hunisi ---
fx, cy = 10.6, 4.3
t = np.linspace(0, 2 * np.pi, 300)
xs = fx + 1.3 * np.sin(t); ys = cy + np.cos(t) * np.where(np.cos(t) < 0, 2.0, 1.3)
ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, fc="white", ec="none", zorder=1))
sinir = cy - 0.5
alt = ys < sinir
ax.add_patch(patches.Polygon(np.c_[xs[alt], ys[alt]][np.argsort(np.arctan2(ys[alt] - cy, xs[alt] - fx))], closed=True, fc=MAVI_ACIK, ec="none", zorder=2))
ust = (ys >= sinir) & (ys < cy + 0.75)
xx = np.linspace(-1.29, 1.29, 80)
ytop = np.minimum(cy + 0.75, cy + 1.3 * np.sqrt(np.clip(1 - (xx / 1.3) ** 2, 0, 1)))
ylow = np.maximum(sinir, cy - 2.0 * np.sqrt(np.clip(1 - (xx / 1.3) ** 2, 0, 1)))
ax.fill_between(fx + xx, ylow, ytop, where=ytop > ylow, color=SARI_ACIK, zorder=2)
ax.plot([fx - 1.18, fx + 1.18], [sinir, sinir], color=SARI, lw=1.4, zorder=2.6)
ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, fc="none", ec=SOLUK, lw=2, zorder=3))
ax.add_patch(patches.Rectangle((fx - 0.2, cy + 1.25), 0.4, 0.45, fc=SOLUK, ec="none", zorder=4))  # tıpa
ax.plot([fx, fx], [cy - 2.0, 0.6], **K)
ax.add_patch(patches.Rectangle((fx - 0.45, 1.35), 0.9, 0.22, fc=SOLUK, ec="none", zorder=4))  # musluk
ax.plot([fx - 1.1, fx - 1.1, fx + 1.1, fx + 1.1], [1.0, 0, 0, 1.0], **K)
ax.add_patch(patches.Rectangle((fx - 1.07, 0.03), 2.14, 0.45, fc=MAVI_ACIK, ec="none", zorder=2))
ax.text(fx, cy + 0.15, "zeytinyağı", ha="center", va="center", fontsize=11, color=SARI, zorder=5)
ax.text(fx, cy - 1.1, "su", ha="center", va="center", fontsize=11, color=MAVI, zorder=5)
ax.text(fx - 1.5, cy + 0.15, "az yoğun\nüstte", ha="right", va="center", fontsize=10.5, color=SARI, linespacing=1.1)
ax.text(fx - 1.5, cy - 1.1, "çok yoğun\naltta", ha="right", va="center", fontsize=10.5, color=MAVI, linespacing=1.1)
ax.text(fx - 0.6, 1.45, "musluk", ha="right", va="center", fontsize=10.5, color=SOLUK)
ax.text(fx, -0.35, "Ayırma hunisi\n(yoğunluk farkı)", ha="center", va="top", **E, linespacing=1.15)
kaydet(fig, __file__)
