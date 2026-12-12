import sys; sys.path.insert(0, "tools")
from cizim import *

# Divan nesir türleri konularına göre dört grupta (yaklaşık gruplama)
gruplar = [
    ("Kişiler", [("Tezkire", "şairlerin hayatı"), ("Siyer", "Peygamberin hayatı")], YESIL, YESIL_ACIK),
    ("Yerler", [("Seyahatname", "gezilen yerler"), ("Sefaretname", "elçinin izlenimleri"), ("Şehrengiz", "bir şehrin güzellikleri")], MAVI, MAVI_ACIK),
    ("Devlet ve savaş", [("Vakayiname", "resmî tarih"), ("Gazavatname", "savaş ve zaferler"), ("Siyasetname", "yöneticilik sanatı")], KIRMIZI, KIRMIZI_ACIK),
    ("Toplum ve öğüt", [("Surname", "şenlikler"), ("Pendname", "din, ahlak öğüdü"), ("Kıyafetname", "görünüş ve karakter"), ("Münşeat", "mektup derlemesi")], SARI, SARI_ACIK),
]
fig, ax = sekil(6.4, 6.0)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 15.2)
y = 15.0
for ad, turler, renk, acik in gruplar:
    yuk = len(turler) * 1.0 + 0.2
    ax.add_patch(patches.FancyBboxPatch((0.05, y - yuk), 2.9, yuk, boxstyle="round,pad=0.03,rounding_size=0.25", fc=renk, ec=renk))
    ax.text(1.5, y - yuk / 2, ad.replace(" ve ", "\nve "), ha="center", va="center", fontsize=11.5, color="white", fontweight="bold", linespacing=1.2)
    for j, (tur, konu) in enumerate(turler):
        yy = y - 0.6 - j * 1.0
        ax.add_patch(patches.FancyBboxPatch((3.2, yy - 0.42), 6.75, 0.84, boxstyle="round,pad=0.02,rounding_size=0.15", fc=acik, ec=renk, lw=1))
        ax.text(3.4, yy, tur, ha="left", va="center", fontsize=11.5, color=YAZI, fontweight="bold")
        ax.text(6.55, yy, konu, ha="left", va="center", fontsize=10.5, color=SOLUK)
    y -= yuk + 0.4
kaydet(fig, __file__)
