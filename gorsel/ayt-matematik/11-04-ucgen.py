import sys; sys.path.insert(0, "tools")
from cizim import *

# Ders, bölüm 2: tan α = t iken 2α açılı dik üçgen: komşu 1 − t², karşı 2t, hipotenüs 1 + t².
# t = 1/2 için ölçekli (4 katı): komşu 3, karşı 4, hipotenüs 5.
fig, ax = sekil(5.2, 4.2)
ax.set_aspect("equal"); ax.axis("off")
A, B, C = np.array([0, 0.]), np.array([3, 0.]), np.array([3, 4.])
ax.fill(*zip(A, B, C), color=MAVI_ACIK, zorder=1)
ax.plot(*zip(A, B, C, A), color=YAZI, lw=2, zorder=2)
s = 0.3
ax.plot([3 - s, 3 - s, 3], [0, s, s], color=YAZI, lw=1.3)
aci(ax, A, B, C, r=0.7, ad="2α", renk=YESIL)
ax.text(1.5, -0.22, "1 − t²", ha="center", va="top", fontsize=14, color=MAVI)
ax.text(3.15, 2, "2t", ha="left", va="center", fontsize=14, color=MAVI)
ax.text(1.25, 2.25, "1 + t²", ha="right", va="bottom", fontsize=14, color=MAVI, rotation=0)
ax.text(1.5, -0.75, "t = 1/2 için kenarlar 3/4, 1, 5/4 (oran 3 : 4 : 5)", ha="center", va="top", fontsize=11, color=SOLUK)
ax.set_xlim(-0.6, 4.2); ax.set_ylim(-1.2, 4.3)
kaydet(fig, __file__)
