import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (x + 3)(x − 1)(x − 4)/8 ve g(x) = −x + 2, ikisi de [−4, 5] aralığında.
# f kökleri −3, 1, 4; g kökü 2. f(x)·g(x) ≤ 0 olan tam sayılar: −4, −3, 1, 2, 4, 5.
f = lambda t: (t + 3) * (t - 1) * (t - 4) / 8
fig, ax = sekil(6.4, 4.6)
eksenler(ax, x=(-4.7, 5.9), y=(-5.6, 6.6))
ax.set_xticks(range(-4, 6)); ax.set_yticks(range(-5, 7))
ax.set_xticklabels(["−4", "", "", "", "", "1", "2", "", "4", "5"])
# −3 eksenin üstünde: altta f grafiği bu etiketin üstünden geçiyor.
ax.text(-3.08, 0.3, "−3", ha="right", va="bottom", fontsize=13, color=SOLUK); ax.set_yticklabels([])
xs = np.linspace(-4, 5, 300); ax.plot(xs, f(xs), color=MAVI); ax.plot([-4, 5], [6, -3], color=YESIL)
nokta(ax, -4, f(-4), renk=MAVI); nokta(ax, 5, f(5), renk=MAVI); nokta(ax, -4, 6, renk=YESIL); nokta(ax, 5, -3, renk=YESIL)
ax.text(5.2, 3.6, "f", color=MAVI, fontsize=15, fontweight="bold")
ax.text(-3.6, 5.6, "g", color=YESIL, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
