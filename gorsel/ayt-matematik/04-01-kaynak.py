import sys; sys.path.insert(0, "tools")
from cizim import *

# x² + y² − xy − 16 = 0 (kapalı eğri) ve x² + y = 9 (parabol); 4 kesişim noktası.
fig, ax = sekil(5.0, 5.2)
eksenler(ax, x=(-5.6, 5.6), y=(-5.6, 9.8)); ax.set_aspect("equal")
ax.set_xticks(range(-5, 6)); ax.set_yticks(range(-5, 10))
ax.set_xticklabels(["", "−4", "", "−2", "", "", "", "2", "", "4", ""]); ax.set_yticklabels(["", "−4", "", "−2", "", "", "", "2", "", "4", "", "6", "", "8", ""])
g = np.linspace(-6, 6, 600); X, Y = np.meshgrid(g, np.linspace(-6, 10, 800))
ax.contour(X, Y, X**2 + Y**2 - X * Y - 16, levels=[0], colors=[MOR] if "MOR" in globals() else [YESIL], linewidths=2.2)
xs = np.linspace(-3.9, 3.9, 200); ax.plot(xs, 9 - xs**2, color=MAVI)
for r in np.roots([1, 1, -17, -9, 65]): nokta(ax, r.real, 9 - r.real**2, renk=KIRMIZI)
ax.text(0.5, 9.0, "x² + y = 9", color=MAVI, fontsize=12)
ax.text(-5.5, -5.3, "x² + y² − xy − 16 = 0", color=YESIL, fontsize=12)
kaydet(fig, __file__)
