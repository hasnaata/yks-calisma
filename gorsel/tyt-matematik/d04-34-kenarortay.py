import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 34: A'da dik ABC üçgeni; AH yükseklik (12), AM kenarortay (13). BH = 8, HM = 5, MC = 13.
B = np.array([0.0, 0.0]); C = np.array([26.0, 0.0]); H = np.array([8.0, 0.0]); M = np.array([13.0, 0.0]); A = np.array([8.0, 12.0])
print("A açısı", np.degrees(np.arccos(np.dot(B - A, C - A) / np.linalg.norm(B - A) / np.linalg.norm(C - A))), "AM", np.linalg.norm(A - M))
def dik(K, P, Q, r=0.9):
    u = (P - K) / np.linalg.norm(P - K) * r; w = (Q - K) / np.linalg.norm(Q - K) * r
    ax.plot(*zip(K + u, K + u + w, K + w), color=YAZI, lw=1.2)
def centik(P, Q, n=1):
    Mx = (P + Q) / 2; u = (Q - P) / np.linalg.norm(Q - P); w = np.array([-u[1], u[0]])
    for k in range(n):
        o = Mx + (k - (n - 1) / 2) * 0.45 * u
        ax.plot(*zip(o - 0.5 * w, o + 0.5 * w), color=YAZI, lw=1.4)
fig, ax = sekil(6.0, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8, ls="--")
ax.plot(*zip(A, M), color=MAVI)
dik(A, B, C, r=1.4); dik(H, C, A, r=0.8)
# BM = MC: BC'nin altında, uçları çizgili iki ölçü çizgisi; her birinin ortasında çift çentik
def olcu(P, Q, y):
    ax.plot([P[0], Q[0]], [y, y], color=SOLUK, lw=1.3)
    for X in (P, Q): ax.plot([X[0], X[0]], [y - 0.45, y + 0.45], color=SOLUK, lw=1.3)
    centik(np.array([P[0], y]), np.array([Q[0], y]), 2)
olcu(B, M, -2.3); olcu(M, C, -2.3)
for P in (A, B, C, H, M): nokta(ax, *P)
ax.text(A[0], A[1] + 0.6, "A", ha="center", va="bottom")
ax.text(B[0] - 0.6, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.6, C[1], "C", ha="left", va="center")
ax.text(H[0], H[1] - 0.6, "H", ha="center", va="top")
ax.text(M[0], M[1] - 0.6, "M", ha="center", va="top")
ax.text(H[0] - 0.4, 5.0, "12", ha="right", va="center", color=KIRMIZI)
ax.text(11.4, 6.4, "13", ha="left", va="center", color=MAVI)
ax.annotate("", xy=(B[0], -3.8), xytext=(H[0], -3.8), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.4))
ax.text(4.0, -4.1, "?", ha="center", va="top", color=KIRMIZI, fontsize=15)
ax.set_xlim(-2, 28); ax.set_ylim(-6.0, 14.2)
kaydet(fig, __file__)
