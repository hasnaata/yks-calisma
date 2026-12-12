"""tools/veri/*.json harita verisini Natural Earth'ten üretir (bir kez çalıştırılır; harita.py bu dosyalara dayanır).

Kullanım:
    uv pip install --python .venv/bin/python shapely      # yalnızca bu betik için
    .venv/bin/python tools/harita_veri.py /gecici/klasor   # ham GeoJSON dosyaları oraya iner (depoya girmez)

Kaynak: https://github.com/nvkelso/natural-earth-vector (geojson/), kamu malı.
Çıktı biçimi: her katman bir liste. Çokgen = halkalar listesi [dış, delik...]; halka ve çizgi = düz liste [boylam, enlem, boylam, enlem, ...].
Dış halkalar saat yönünün tersine, delikler saat yönünde (matplotlib doldurmada delikleri doğru boşaltsın diye)."""
import json, sys, pathlib, urllib.request
from shapely.geometry import shape, box, Polygon, MultiPolygon, LineString, MultiLineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union, linemerge

KAYNAK = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
HEDEF = pathlib.Path(__file__).resolve().parent / "veri"
TR_KUTU = (19, 30, 50, 48)          # ayrıntılı Türkiye ve çevresi: batı, güney, doğu, kuzey

def oku(ham, ad):
    yol = ham / f"{ad}.geojson"
    if not yol.exists():
        print("indiriliyor:", ad); urllib.request.urlretrieve(KAYNAK + yol.name, yol)
    return json.loads(yol.read_text(encoding="utf8"))["features"]

def duz(koordinatlar, h):
    return [round(v, h) for nokta in koordinatlar for v in nokta[:2]]

def cokgenler(geometriler, tol, en_az, h=2, kutu=None):
    """Çokgenleri (isteğe bağlı) kutuya kırpar, sadeleştirir, küçükleri atar."""
    cikti = []
    for g in geometriler:
        if kutu is not None: g = g.intersection(box(*kutu))
        g = g.simplify(tol, preserve_topology=True)
        for p in getattr(g, "geoms", [g]):
            if not isinstance(p, Polygon) or p.area < en_az: continue
            p = orient(p, 1.0)
            cikti.append([duz(p.exterior.coords, h)] + [duz(i.coords, h) for i in p.interiors if Polygon(i).area >= en_az])
    return cikti

def cizgiler(geometriler, tol, en_az=0, h=2, kutu=None):
    cikti = []
    for g in geometriler:
        if kutu is not None: g = g.intersection(box(*kutu))
        g = g.simplify(tol)
        for c in getattr(g, "geoms", [g]):
            if isinstance(c, LineString) and len(c.coords) > 1 and c.length >= en_az: cikti.append(duz(c.coords, h))
    return cikti

def geo(ozellikler, kosul=lambda p: True):
    return [shape(f["geometry"]) for f in ozellikler if f["geometry"] and kosul(f["properties"])]

def yaz(ad, veri):
    yol = HEDEF / f"{ad}.json"
    yol.write_text(json.dumps(veri, separators=(",", ":")), encoding="utf8")
    print(f"{yol.name}: {yol.stat().st_size // 1024} KB", {k: sum(len(r) for x in v for r in (x if isinstance(x[0], list) else [x])) // 2 for k, v in veri.items()})

def main(ham):
    ham = pathlib.Path(ham); ham.mkdir(parents=True, exist_ok=True); HEDEF.mkdir(exist_ok=True)
    yaz("dunya110", {"kara": cokgenler(geo(oku(ham, "ne_110m_land")), 0.15, 0.5),
                     "sinir": cizgiler(geo(oku(ham, "ne_110m_admin_0_boundary_lines_land")), 0.15)})
    yaz("dunya50", {"kara": cokgenler(geo(oku(ham, "ne_50m_land")), 0.04, 0.02),
                    "sinir": cizgiler(geo(oku(ham, "ne_50m_admin_0_boundary_lines_land")), 0.04),
                    "gol": cokgenler(geo(oku(ham, "ne_50m_lakes"), lambda p: p.get("scalerank", 9) <= 3), 0.04, 0.1),
                    "akarsu": cizgiler(geo(oku(ham, "ne_50m_rivers_lake_centerlines"), lambda p: p.get("scalerank", 9) <= 4), 0.04, 1)})
    # Türkiye ve çevresi (10m): kara, Türkiye, ülke sınırları, il sınırları, akarsular, göller; tr_ ile başlayanlar Türkiye'ye kırpılmış.
    tr = geo(oku(ham, "ne_10m_admin_0_countries"), lambda p: p["ADM0_A3"] == "TUR")
    kara = unary_union(geo(oku(ham, "ne_10m_land"))).intersection(box(*TR_KUTU))
    # Akarsular: Natural Earth'ün ana akarsuları + Avrupa ekinden denize ulaşan adlı akarsular (kollar alınmaz).
    kiyi = kara.boundary.difference(box(*TR_KUTU).exterior.buffer(0.01))
    adli = {}
    for f in oku(ham, "ne_10m_rivers_europe"):
        if f["properties"].get("name"): adli.setdefault(f["properties"]["name"], []).append(shape(f["geometry"]))
    denize = [unary_union(g) for g in adli.values() if unary_union(g).distance(kiyi) < 0.03]
    akarsu = linemerge(unary_union(geo(oku(ham, "ne_10m_rivers_lake_centerlines")) + denize).intersection(box(*TR_KUTU)))
    gol = unary_union(geo(oku(ham, "ne_10m_lakes"))).intersection(box(*TR_KUTU))
    yaz("turkiye10", {"kara": cokgenler([kara], 0.012, 0.002),
                      "turkiye": cokgenler(tr, 0.012, 0.002),
                      "sinir": cizgiler(geo(oku(ham, "ne_10m_admin_0_boundary_lines_land")), 0.012, kutu=TR_KUTU),
                      "il": cizgiler([linemerge(unary_union(geo(oku(ham, "ne_10m_admin_1_states_provinces_lines"), lambda p: p.get("ADM0_A3") == "TUR")))], 0.015),
                      "gol": cokgenler([gol], 0.012, 0.01),
                      "akarsu": cizgiler([akarsu], 0.015, 0.3),
                      "tr_gol": cokgenler([gol.intersection(unary_union(tr))], 0.012, 0.01),
                      "tr_akarsu": cizgiler([akarsu.intersection(unary_union(tr))], 0.015, 0.3)})

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])
