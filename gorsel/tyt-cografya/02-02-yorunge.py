import sys; sys.path.insert(0, "tools")
from cizim import *

# Yörünge (eğik bakış). Eksen her konumda aynı yöne, dikeyle 23°27' (23,45°) açı yapar (gerçek açı).
# Yörüngenin basıklığı ve Güneş'in merkezden kayması görünür olsun diye abartıldı.
A, B, r, E = 4.2, 1.7, 0.5, 23.45
n = np.array([np.sin(np.radians(E)), np.cos(np.radians(E))])
fig, ax = sekil(6.4, 3.9)
ax.set_aspect("equal"); ax.axis("off")
t = np.linspace(0, 2 * np.pi, 300)
ax.plot(A * np.cos(t), B * np.sin(t), color=SOLUK, lw=1.3)
for aci_ in (np.radians(135), np.radians(315)):   # dolanma yönü okları (saat yönünün tersi)
    p, q = (A * np.cos(aci_), B * np.sin(aci_)), (A * np.cos(aci_ + 0.08), B * np.sin(aci_ + 0.08))
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3, mutation_scale=16))
gunes = (0.35, 0)
ax.add_patch(patches.Circle(gunes, 0.45, facecolor="#f2b632", edgecolor=SARI, lw=1.2, zorder=4))
ax.text(gunes[0], -0.62, "Güneş", ha="center", va="top", fontsize=11, color=SARI)

def dunya(x, y, gece=None):
    ax.add_patch(patches.Circle((x, y), r, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4, zorder=5))
    if gece == "sol": ax.add_patch(patches.Wedge((x, y), r, 90, 270, facecolor="#9aa3b5", edgecolor="none", zorder=6))
    if gece == "sag": ax.add_patch(patches.Wedge((x, y), r, -90, 90, facecolor="#9aa3b5", edgecolor="none", zorder=6))
    ax.plot([x - 0.85 * n[0], x + 0.85 * n[0]], [y - 0.85 * n[1], y + 0.85 * n[1]], color=YAZI, lw=1.5, zorder=7)
    ax.plot([x - r * n[1], x + r * n[1]], [y + r * n[0], y - r * n[0]], color=KIRMIZI, lw=1.1, zorder=7)

dunya(-A, 0, "sol"); dunya(A, 0, "sag"); dunya(0, B); dunya(0, -B)
# 23°27' açısı (21 Haziran konumunda)
ax.plot([-A, -A], [0, 1.05], color=SOLUK, lw=1, ls=(0, (3, 2)), zorder=7)
ax.add_patch(patches.Arc((-A, 0), 1.7, 1.7, theta1=90 - E, theta2=90, color=KIRMIZI, lw=1.4, zorder=8))
ax.text(-A + 0.2, 1.08, "23°27'", color=KIRMIZI, fontsize=10, ha="left", va="bottom")
ax.text(-A, -1.08, "21 Haziran", ha="center", va="top", fontsize=12)
ax.text(-A, -1.48, "Günöte: 4 Temmuz", ha="center", va="top", fontsize=10, color=SOLUK)
ax.text(A, -1.08, "21 Aralık", ha="center", va="top", fontsize=12)
ax.text(A, -1.48, "Günberi: 3 Ocak", ha="center", va="top", fontsize=10, color=SOLUK)
ax.text(0.75, B + 0.3, "21 Mart", ha="left", va="center", fontsize=12)
ax.text(0.75, -B - 0.3, "23 Eylül", ha="left", va="center", fontsize=12)
ax.set_xlim(-5.0, 5.0); ax.set_ylim(-2.6, 2.7)
kaydet(fig, __file__)
