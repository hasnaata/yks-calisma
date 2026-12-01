import sys; sys.path.insert(0, "tools")
from cizim import *

# Basit damıtma düzeneği (şematik): bek, damıtma balonu, termometre, soğutucu, toplama kabı.
fig, ax = sekil(6.4, 4.6)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.6, 13.2); ax.set_ylim(-1.6, 8.6)
K = dict(color=SOLUK, lw=2, zorder=3, solid_capstyle="round")

# Bek (ısıtıcı) ve alev
ax.add_patch(patches.Rectangle((1.3, 0), 1.0, 0.25, fc=SOLUK, ec="none", zorder=3))
ax.add_patch(patches.Rectangle((1.65, 0.25), 0.3, 1.0, fc="white", ec=SOLUK, lw=2, zorder=3))
ax.add_patch(patches.Polygon([(1.55, 1.3), (2.05, 1.3), (1.8, 2.15)], closed=True, fc=SARI_ACIK, ec=SARI, lw=1.6, zorder=3))
# Balon (r = 1.2, merkez (1.8, 3.6)), içinde tuzlu su
cx, cy, r = 1.8, 3.6, 1.2
ax.add_patch(patches.Circle((cx, cy), r, fc="white", ec=SOLUK, lw=2, zorder=2))
u = np.linspace(np.radians(200), np.radians(340), 80)
ax.add_patch(patches.Polygon(np.c_[cx + (r - 0.06) * np.cos(u), cy + (r - 0.06) * np.sin(u)], closed=True, fc=MAVI_ACIK, ec="none", zorder=2.5))
for (px, py) in [(1.2, 3.0), (1.7, 2.75), (2.2, 3.05), (2.5, 2.8), (1.5, 3.2)]:
    ax.add_patch(patches.Circle((px, py), 0.07, fc=MAVI, ec="none", zorder=2.6))
# Boyun
nx0, nx1, ntop = cx - 0.25, cx + 0.25, 6.3
ax.add_patch(patches.Rectangle((nx0, cy + r - 0.15), 0.5, ntop - cy - r + 0.15, fc="white", ec="none", zorder=2.7))
ax.plot([nx0, nx0], [cy + r - 0.08, ntop], **K); ax.plot([nx1, nx1], [cy + r - 0.08, 5.65], **K)
ax.plot([nx1, nx1], [5.95, ntop], **K)
ax.add_patch(patches.Rectangle((nx0 - 0.05, ntop), 0.6, 0.3, fc=SOLUK, ec="none", zorder=3))  # tıpa
# Termometre: hazne yan kolun hizasında
ax.add_patch(patches.Rectangle((cx - 0.06, 5.6), 0.12, 2.6, fc="white", ec=KIRMIZI, lw=1.4, zorder=4))
ax.add_patch(patches.Circle((cx, 5.6), 0.13, fc=KIRMIZI, ec="none", zorder=4))
# Yan kol: (nx1, 5.8) -> soğutucu girişi
x_a, y_a = nx1, 5.8
x_b, y_b = 5.2, 4.9
ax.plot([x_a, x_b], [y_a + 0.15, y_b + 0.15], **K); ax.plot([x_a, x_b], [y_a - 0.15, y_b - 0.15], **K)
# Soğutucu (eğik): iç boru ve dış ceket
x_c, y_c = 10.0, 2.9
d = np.array([x_c - x_b, y_c - y_b]); d /= np.hypot(*d); nrm = np.array([-d[1], d[0]])
p0 = np.array([x_b, y_b]); p1 = np.array([x_c, y_c])
for s in (0.15, -0.15):
    ax.plot(*np.c_[p0 + s * nrm, p1 + s * nrm], **K)
j0 = p0 + 0.6 * d; j1 = p1 - 0.6 * d
ceket = [j0 + 0.55 * nrm, j1 + 0.55 * nrm, j1 - 0.55 * nrm, j0 - 0.55 * nrm]
ax.add_patch(patches.Polygon(ceket, closed=True, fc=MAVI_ACIK, ec=SOLUK, lw=2, zorder=2))
# Su giriş (alt uç) ve çıkış (üst uç) bağlantıları
alt = j1 - 0.3 * d - 0.55 * nrm; ust = j0 + 0.3 * d + 0.55 * nrm
ax.plot([alt[0], alt[0]], [alt[1], alt[1] - 0.7], **K)
ax.plot([ust[0], ust[0]], [ust[1], ust[1] + 0.7], **K)
ax.annotate("", xy=(alt[0], alt[1] - 0.05), xytext=(alt[0], alt[1] - 1.1), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.8), zorder=5)
ax.annotate("", xy=(ust[0], ust[1] + 1.1), xytext=(ust[0], ust[1] + 0.1), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.8), zorder=5)
# Uç ve damla, toplama kabı (erlen)
ax.plot([x_c, x_c + 0.3], [y_c, y_c - 0.75], **K)
ex = x_c + 0.3
ax.add_patch(patches.Polygon([(ex - 0.9, 0), (ex + 0.9, 0), (ex + 0.25, 1.6), (ex + 0.25, 2.2), (ex - 0.25, 2.2), (ex - 0.25, 1.6)],
                             closed=True, fc="white", ec=SOLUK, lw=2, zorder=2))
ax.add_patch(patches.Polygon([(ex - 0.84, 0.05), (ex + 0.84, 0.05), (ex + 0.6, 0.65), (ex - 0.6, 0.65)], closed=True, fc=MAVI_ACIK, ec="none", zorder=2.5))
ax.add_patch(patches.Circle((ex, 1.75), 0.08, fc=MAVI, ec="none", zorder=4))
ax.plot([-0.4, 13.0], [0, 0], color=CIZGI, lw=1.5)

# Etiketler
E = dict(fontsize=11.5, color=YAZI)
ax.text(3.2, 2.75, "Damıtma balonu\n(tuzlu su)", ha="left", va="center", **E, linespacing=1.1)
ax.text(cx + 0.35, 8.0, "Termometre", ha="left", va="center", **E)
ax.text(2.3, 0.6, "Isıtıcı", ha="left", va="center", **E)
m = (j0 + j1) / 2 + 0.25 * d + 0.85 * nrm
ax.text(m[0], m[1], "Soğutucu", ha="left", va="bottom", **E)
ax.text(alt[0] - 0.25, alt[1] - 1.0, "soğuk su\ngirişi", ha="right", va="center", fontsize=10.5, color=MAVI, linespacing=1.0)
ax.text(ust[0] + 0.25, ust[1] + 0.9, "su çıkışı", ha="left", va="center", fontsize=10.5, color=MAVI)
ax.text(ex, -0.25, "Toplama kabı\n(destilat: saf su)", ha="center", va="top", **E, linespacing=1.1)
kaydet(fig, __file__)
