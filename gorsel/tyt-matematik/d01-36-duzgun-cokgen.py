import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 36: düzgün çokgenin ardışık A, B, C köşeleri; m(BAC) = 10°. Çokgen 18 kenarlı; yalnızca bir parçası çizilir.
n = 18; R = 6.0; d = 360 / n
kose = lambda k: np.array([R * np.cos(np.radians(90 + k * d)), R * np.sin(np.radians(90 + k * d))])
P = [kose(k) for k in (-2, -1, 0, 1, 2)]   # sırayla: ..., C, B, A, ... (saat yönünün tersine)
C, B, A = P[1], P[2], P[3]
uz = lambda X, Y: float(np.linalg.norm(X - Y))
print("BAC", np.degrees(np.arccos(np.dot(B - A, C - A) / uz(A, B) / uz(A, C))))
fig, ax = sekil(5.5, 2.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(*P), color=YAZI)
for X, Y in ((P[0], kose(-2.6)), (P[4], kose(2.6))):
    ax.plot(*zip(X, X + (Y - X) * 0.9), color=YAZI, ls=":", lw=1.6)
ax.plot(*zip(A, C), color=KIRMIZI, lw=1.6, ls="--")
for X in P: nokta(ax, *X)
ax.text(A[0] - 0.15, A[1] + 0.25, "A", ha="right", va="bottom")
ax.text(B[0], B[1] + 0.3, "B", ha="center", va="bottom")
ax.text(C[0] + 0.15, C[1] + 0.25, "C", ha="left", va="bottom")
aci(ax, A, B, C, r=0.8, ad="")
# Açı çok dar; etiket A'nın hemen sağ altında, okla yayın ortasına bağlanır.
orta = np.radians(np.degrees(np.arctan2(*(B - A)[::-1])) - 5)
yay = A + 0.8 * np.array([np.cos(orta), np.sin(orta)])
ax.annotate("10°", xy=yay, xytext=(A[0] + 0.9, A[1] - 0.75), ha="left", va="center", color=MAVI, fontsize=12,
            arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.2, shrinkA=2, shrinkB=1, mutation_scale=10))
ax.set_xlim(-4.3, 4.3); ax.set_ylim(kose(2.6)[1] - 0.3, R + 0.9)
kaydet(fig, __file__)
