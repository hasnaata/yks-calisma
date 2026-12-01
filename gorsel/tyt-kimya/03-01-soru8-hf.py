import sys; sys.path.insert(0, "tools")
from cizim import *

# HF molekülleri zincir hâlinde: düz çizgi molekül içi bağ, noktalı çizgi moleküller arası etkileşim. Adlar verilmez, yalnızca 1 ve 2.
fig, ax = sekil(6, 2.6)
ax.set_aspect("equal"); ax.axis("off")
bag, hb = 1.0, 1.7
# Zikzak: her F'de yön değişir
noktalar, p, aci_ = [], np.array([0.0, 0.0]), np.radians(20)
for i in range(6):
    noktalar.append(p.copy())
    uz = bag if i % 2 == 0 else hb
    yon = aci_ if (i // 2) % 2 == 0 else -aci_
    p = p + uz * np.array([np.cos(yon), np.sin(yon)])
for i in range(5):
    a, b = noktalar[i], noktalar[i + 1]
    if i % 2 == 0:
        ax.plot([a[0], b[0]], [a[1], b[1]], color=YAZI, lw=3.2, zorder=3)
    else:
        u = (b - a) / np.linalg.norm(b - a); s, e = a + 0.3 * u, b - 0.42 * u
        ax.plot([s[0], e[0]], [s[1], e[1]], color=YAZI, lw=2.4, ls=(0, (1.2, 1.6)), zorder=2)
for i, q in enumerate(noktalar):
    if i % 2 == 0:
        ax.add_patch(patches.Circle(q, 0.27, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.5, zorder=4))
        ax.text(*q, "H", ha="center", va="center", fontsize=12, color=MAVI, fontweight="bold", zorder=5)
    else:
        ax.add_patch(patches.Circle(q, 0.42, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.5, zorder=4))
        ax.text(*q, "F", ha="center", va="center", fontsize=14, color=YESIL, fontweight="bold", zorder=5)
def etiket(i, ad, dy):
    m = (noktalar[i] + noktalar[i + 1]) / 2
    ax.annotate(ad, xy=m, xytext=(m[0], m[1] + dy), ha="center", va="center", fontsize=14, fontweight="bold",
                color=KIRMIZI, arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=1))
etiket(2, "1", 0.95); etiket(3, "2", -0.95)
xs = [q[0] for q in noktalar]; ys = [q[1] for q in noktalar]
ax.set_xlim(min(xs) - 0.6, max(xs) + 0.6); ax.set_ylim(min(ys) - 1.4, max(ys) + 1.4)
kaydet(fig, __file__)
