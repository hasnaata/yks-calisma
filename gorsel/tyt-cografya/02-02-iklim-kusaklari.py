import sys; sys.path.insert(0, "tools")
from cizim import *

# Matematik iklim kuşakları. Enlem çizgileri yandan bakışta y = R·sin(enlem) yüksekliğinde (gerçek konum).
R = 2.5
fig, ax = sekil(6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
def bant(f1, f2, renk):
    y1, y2 = R * np.sin(np.radians(f1)), R * np.sin(np.radians(f2))
    y = np.linspace(y1, y2, 200); x = np.sqrt(np.maximum(R ** 2 - y ** 2, 0))
    ax.fill_betweenx(y, -x, x, color=renk, lw=0)
bant(-23.45, 23.45, KIRMIZI_ACIK); bant(23.45, 66.55, SARI_ACIK); bant(-66.55, -23.45, SARI_ACIK)
bant(66.55, 90, MAVI_ACIK); bant(-90, -66.55, MAVI_ACIK)
ax.add_patch(patches.Circle((0, 0), R, fill=False, edgecolor=SOLUK, lw=1.6))
for f, ad in ((66.55, "Kuzey Kutup Dairesi 66°33' K"), (23.45, "Yengeç Dönencesi 23°27' K"), (0, "Ekvator 0°"),
              (-23.45, "Oğlak Dönencesi 23°27' G"), (-66.55, "Güney Kutup Dairesi 66°33' G")):
    y = R * np.sin(np.radians(f)); x = R * np.cos(np.radians(f))
    ax.plot([-x, x], [y, y], color=YAZI if f == 0 else SOLUK, lw=1.4 if f == 0 else 1.1, ls="-" if f == 0 else (0, (4, 3)))
    ax.plot([x, 2.75], [y, y], color=CIZGI, lw=0.8)
    ax.text(2.85, y, ad, fontsize=11, va="center", ha="left")
for y, ad, renk in ((0.0, "Tropikal kuşak", KIRMIZI), (1.73, "Orta kuşak", SARI), (-1.73, "Orta kuşak", SARI),
                    (2.82, "Kutup kuşağı", MAVI), (-2.82, "Kutup kuşağı", MAVI)):
    ax.text(0, y + (0.32 if y == 0 else 0), ad, ha="center", va="center", fontsize=11 if abs(y) > 2 else 12, color=renk, fontweight="bold")
ax.set_xlim(-2.6, 8.0); ax.set_ylim(-3.05, 3.05)
for s_ in (1, -1): ax.plot([0, 0], [s_ * 2.42, s_ * 2.68], color=MAVI, lw=1)
kaydet(fig, __file__)
