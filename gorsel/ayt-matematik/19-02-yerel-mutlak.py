import sys; sys.path.insert(0, "tools")
from cizim import *

# [a, b] = [−4, 5] aralığında tanımlı f. Tepe ve çukurlar arasında kosinüs parçaları (tepe/çukurda türev 0).
P = [(-4, 1), (-2.5, 4), (-0.5, 1.5), (1.5, 3), (3.5, -1.5), (5, 5)]
def f(t):
    t = np.asarray(t, dtype=float); y = np.zeros_like(t)
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        m = (t >= x1) & (t <= x2); u = (t[m] - x1) / (x2 - x1)
        y[m] = y1 + (y2 - y1) * (1 - np.cos(np.pi * u)) / 2
    return y
fig, ax = sekil(6.2, 4.4)
eksenler(ax, x=(-4.8, 6.4), y=(-2.6, 6.4), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-4, 5, 500); ax.plot(xs, f(xs), color=MAVI)
nokta(ax, -4, 1, renk=MAVI); nokta(ax, 5, 5, renk=KIRMIZI)
ax.text(-4, -0.3, "a", ha="center", va="top", fontsize=12); ax.text(5, -0.3, "b", ha="center", va="top", fontsize=12)
ax.plot([-4, -4], [0, 1], "--", color=SOLUK, lw=1); ax.plot([5, 5], [0, 5], "--", color=SOLUK, lw=1)
for x0, y0, s, renk, dy in ((-2.5, 4, "yerel maks.", YESIL, 0.45), (1.5, 3, "yerel maks.", YESIL, 0.45),
                            (-0.5, 1.5, "yerel min.", SARI, -0.5), (3.5, -1.5, "yerel min.\nmutlak min.", SARI, -0.45)):
    nokta(ax, x0, y0, renk=renk)
    ax.text(x0, y0 + dy, s, ha="center", va="bottom" if dy > 0 else "top", fontsize=11.5, color=renk)
ax.text(4.85, 5.35, "mutlak maks.", ha="right", va="bottom", fontsize=11.5, color=KIRMIZI)
ax.text(-0.15, -0.3, "O", ha="right", va="top", fontsize=12)
kaydet(fig, __file__)
