"""Build a plain PDF portfolio from the project images on this site."""

from pathlib import Path

from PIL import Image
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "files" / "Ashraf Ayman Portfolio.pdf"
CACHE = ROOT / "files" / "_pdf_cache"
FONTS = Path(r"C:\Windows\Fonts")

W, H = 841.89, 595.28
MARGIN = 36

PAPER = (0.965, 0.957, 0.941)
INK = (0.12, 0.12, 0.12)
MUTED = (0.38, 0.38, 0.38)
LINE = (0.78, 0.75, 0.70)
WHITE = (1, 1, 1)
ACCENT = (0.09, 0.44, 0.50)

pdfmetrics.registerFont(TTFont("Georgia", str(FONTS / "georgia.ttf")))
pdfmetrics.registerFont(TTFont("Georgia-Bold", str(FONTS / "georgiab.ttf")))
pdfmetrics.registerFont(TTFont("Calibri", str(FONTS / "calibri.ttf")))
pdfmetrics.registerFont(TTFont("Calibri-Bold", str(FONTS / "calibrib.ttf")))
pdfmetrics.registerFont(TTFont("Segoe-Semibold", str(FONTS / "seguisb.ttf")))

PROJECTS = [
    {
        "title": "Hospital Drive-Time Coverage",
        "meta": "",
        "text": "Drive-time analysis of how county populations reach specialist hospitals, built with ArcGIS Network Analyst.",
        "images": [
            ("images/Map2_County_30min_Coverage Texas.png", "30- and 60-minute coverage"),
            ("images/ArcGIS Pro Project Screenshot.png", "ArcGIS Pro network analysis"),
        ],
    },
    {
        "title": "OD Travel Time Matrix",
        "meta": "",
        "text": "Origin-destination cost matrix in ArcGIS Pro Network Analyst, for neighborhood-to-neighborhood travel times on a custom road network.",
        "images": [
            ("images/od-00.png", "Travel time matrix"),
            ("images/od-01.png", "City network result"),
        ],
    },
    {
        "title": "Distribution Territory Map",
        "meta": "",
        "text": "Web map of distributor coverage across 854 ZIP3 territories, with region filters and distributor coloring.",
        "layout": "stack-left",
        "images": [
            ("images/AM-01.png", "Territory overview"),
            ("images/AM-02.png", "Distribution regions"),
            ("images/AM-03.png", "Map workspace"),
        ],
    },
    # {
    #     "title": "CAD to Indoor Map",
    #     "meta": "",
    #     "text": "A browser tool that reads a CAD floor plan and builds the GeoJSON the indoor map uses.",
    #     "images": [
    #         ("images/CAD-Converter.png", "CAD floor plan to GeoJSON"),
    #     ],
    # },
    # {
    #     "title": "Pinastra Real Estate Map",
    #     "meta": "",
    #     "text": "Mapbox map of real-estate prices by region, with buy and rent views, search, and filters.",
    #     "images": [
    #         ("images/kuwait01.png", "Price by region"),
    #         ("images/kuwait02.png", "Buy and rent"),
    #         ("images/kuwait03.png", "Search and filters"),
    #     ],
    # },
    {
        "title": "UK Neighbourhood Centre Points",
        "meta": "",
        "text": "Latitude and longitude centroids for about 10,000 March 2024 police neighbourhood boundaries.",
        "layout": "stack-left",
        "images": [
            ("images/centrepoints00.png", "Python conversion script"),
            ("images/centrepoints01.png", "Centre points"),
            ("images/centrepoints02.png", "National coverage"),
        ],
    },
    {
        "title": "GeoAI Detection",
        "meta": "",
        "text": "Esri GeoAI on satellite imagery: parking lots in Valdosta, and vehicles counted over time in Bloomington.",
        "images": [
            ("images/geoAI-valdosta.png", "Parking lots, Valdosta"),
            ("images/parking-geoai.png", "Vehicles, Bloomington"),
        ],
    },
    # {
    #     "title": "COP27, Sharm El-Sheikh",
    #     "meta": "",
    #     "text": "Contributed to the green-area map for a web app showcased at COP27.",
    #     "images": [
    #         ("images/Sharm.png", "Green-area monitoring"),
    #     ],
    # },
    {
        "title": "AIC Land-Use Annotation",
        "meta": "",
        "text": "As GIS Team Lead, managed the production of land-use and crop class polygons on study areas to train AI models for AIC and MCIT.",
        "images": [
            ("images/aic_satelleite.png", "Labeled satellite study area"),
        ],
    },
    {
        "title": "Sabah Water Network",
        "meta": "",
        "text": "A dynamic ArcGIS Pro layout that builds 51 map sheets from the utility water network.",
        "images": [
            ("images/LD-Layout.png", "Map sheet layout"),
        ],
    },
    {
        "title": "ArcGIS Server Sync",
        "meta": "",
        "text": "Fixed REST API calls and synced a local dataset with ArcGIS Server.",
        "images": [
            ("images/adey-project.jpeg", "Synced polygon layer"),
        ],
    },
]

PROJECTS += [
    {
        "title": "Drive-Time Access to Licensed Care",
        "meta": "",
        "text": "Closest facility analysis from each of 42 Census tracts to the nearest licensed hospital or clinic, with population density and poverty context.",
        "images": [
            ("images/Closest Facility within a 10-minute drive - version 03.png", "Drive time to nearest licensed care"),
        ],
    },
    {
        "title": "Operations Dashboards",
        "meta": "",
        "text": "Operations dashboards for 56 engineering projects in South Florida, snowplows in a Utah city, a United States crime index, and an admin dashboard.",
        "layout": "top-row",
        "images": [
            ("images/dash.png", "Snowplows in a Utah city"),
            ("images/FGC-WPB.png", "Projects dashboard"),
            ("images/dash01.webp", "Crime index"),
            ("images/dash03.png", "Admin dashboard"),
        ],
    },
    {
        "title": "GeoAI Railcar Detection",
        "meta": "",
        "text": "Esri GeoAI on aerial imagery to detect and outline railcars across the rail yards of Omaha, Nebraska, with every detection mapped as a polygon along the rail network.",
        "layout": "stack-left",
        "images": [
            ("images/GeoAI_RailCars Detection in Nebraska02.png", "Detections across the city rail network"),
            ("images/GeoAI_RailCars Detection in Nebraska03.png", "Railcar polygons in the yard"),
            ("images/GeoAI_RailCars Detection in Nebraska.png", "Railcars detected on aerial imagery"),
        ],
    },
    {
        "title": "360 Pole Detection",
        "meta": "",
        "text": "Trained a YOLO deep learning model in ArcGIS Pro to detect utility poles in panoramic 360 street imagery, fixed the training dataset format so ArcGIS Pro could read it, and extracted pole XY coordinates as GIS points.",
        "layout": "grid",
        "images": [
            ("images/360Project_image03.jpg", "YOLO pole detection on a 360 image", (0, 0, 1, 0.845)),
            ("images/360Project_image02.jpg", "Detected poles in ArcGIS Pro"),
            ("images/360Project_image.png", "360 image viewer in ArcGIS Online"),
            ("images/360Project_image01.png", "Image locations on the map"),
        ],
    },
    {
        "title": "GIS Explorer",
        "meta": "",
        "text": "A web GIS to explore, measure, and classify spatial data, with area measurement, point density, attribute tables, land-use classification, and print layouts.",
        "layout": "rows",
        "images": [
            ("images/gis-explorer01.png", "Country area, Saudi Arabia"),
            ("images/gis-explorer02.png", "Point density"),
            ("images/gis-explorer03.png", "Point locations"),
            ("images/gis-explorer04.png", "Regions and attributes"),
            ("images/gis-explorer05.png", "Parcel classification"),
            ("images/gis-explorer06.png", "Print layout, Riyadh parcels"),
        ],
    },
]

ORDER = [
    "GeoAI Railcar Detection",
    "GeoAI Detection",
    "360 Pole Detection",
    "GIS Explorer",
    "AIC Land-Use Annotation",
    "Operations Dashboards",
    # "CAD to Indoor Map",
    # "COP27, Sharm El-Sheikh",
    "Drive-Time Access to Licensed Care",
    "Hospital Drive-Time Coverage",
    "Distribution Territory Map",
    "OD Travel Time Matrix",
    "UK Neighbourhood Centre Points",
    "ArcGIS Server Sync",
    "Sabah Water Network",
    # "Pinastra Real Estate Map",
]
PROJECTS.sort(key=lambda p: ORDER.index(p["title"]))

Image.MAX_IMAGE_PIXELS = None


def prepare(rel, size=1800, crop=None):
    CACHE.mkdir(parents=True, exist_ok=True)
    src = ROOT / rel
    key = rel.replace("\\", "_").replace("/", "_").replace(" ", "_")
    if crop:
        key += "-c" + "-".join("%g" % v for v in crop)
    dest = CACHE / ("%s-%d.jpg" % (key, size))
    if dest.exists() and dest.stat().st_mtime > src.stat().st_mtime:
        return str(dest)
    im = Image.open(src)
    if "A" in im.getbands():
        im = im.convert("RGBA")
        box = im.getchannel("A").point(lambda v: 255 if v > 250 else 0).getbbox()
        if box:
            im = im.crop(box)
        flat = Image.new("RGB", im.size, (255, 255, 255))
        flat.paste(im, mask=im.getchannel("A"))
        im = flat
    else:
        im = im.convert("RGB")
    if crop:
        iw, ih = im.size
        im = im.crop((int(iw * crop[0]), int(ih * crop[1]), int(iw * crop[2]), int(ih * crop[3])))
    im.thumbnail((size, size), Image.Resampling.LANCZOS)
    im.save(dest, "JPEG", quality=88, optimize=True, progressive=False)
    return str(dest)


def wrap(text, font, size, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if pdfmetrics.stringWidth(trial, font, size) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def paper(c):
    c.setFillColorRGB(*PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)


def footer(c, number, total):
    c.setStrokeColorRGB(*LINE)
    c.setLineWidth(0.4)
    c.line(MARGIN, 32, W - MARGIN, 32)
    c.setFillColorRGB(*MUTED)
    c.setFont("Calibri", 9)
    c.drawString(MARGIN, 16, "Ashraf Ayman  |  GIS Portfolio")
    c.drawRightString(W - MARGIN, 16, "%d  /  %d" % (number, total))


def fitted(path, bw, bh):
    with Image.open(path) as im:
        iw, ih = im.size
    scale = min(bw / iw, bh / ih)
    return iw * scale, ih * scale


def draw_picture(c, path, x, top, bw, bh):
    dw, dh = fitted(path, bw, bh)
    ox = x + (bw - dw) / 2
    oy = top - dh
    c.setFillColorRGB(*WHITE)
    c.setStrokeColorRGB(*LINE)
    c.setLineWidth(0.6)
    c.rect(ox - 0.3, oy - 0.3, dw + 0.6, dh + 0.6, fill=1, stroke=1)
    c.drawImage(path, ox, oy, dw, dh, mask="auto")
    return ox, oy, dw


def caption(c, text, x, y):
    c.setFillColorRGB(*MUTED)
    c.setFont("Calibri", 9)
    c.drawString(x, y, text)


LINKS = [
    ("Email", "ashrafayman219@gmail.com", "mailto:ashrafayman219@gmail.com"),
    ("Website", "ashrafayman219.github.io/-portfolio", "https://ashrafayman219.github.io/-portfolio/"),
]


def link_icon(c, kind, cx, cy, r):
    c.setFillColorRGB(*ACCENT)
    c.circle(cx, cy, r, fill=1, stroke=0)
    c.setStrokeColorRGB(*WHITE)
    c.setFillColorRGB(*WHITE)
    c.setLineWidth(1)
    if kind == "Email":
        w, h = r * 1.1, r * 0.78
        c.rect(cx - w / 2, cy - h / 2, w, h, fill=0, stroke=1)
        c.line(cx - w / 2, cy + h / 2, cx, cy - h * 0.05)
        c.line(cx, cy - h * 0.05, cx + w / 2, cy + h / 2)
    elif kind == "LinkedIn":
        c.setFont("Calibri-Bold", r * 1.15)
        c.drawCentredString(cx + 0.3, cy - r * 0.38, "in")
    else:
        g = r * 0.58
        c.circle(cx, cy, g, fill=0, stroke=1)
        c.ellipse(cx - g * 0.42, cy - g, cx + g * 0.42, cy + g, fill=0, stroke=1)
        c.line(cx - g, cy, cx + g, cy)


def link_cards(c, x, y, w, h, gap):
    for label, shown, url in LINKS:
        c.setStrokeColorRGB(*LINE)
        c.setLineWidth(0.8)
        c.roundRect(x, y, w, h, h / 2, fill=0, stroke=1)
        link_icon(c, label, x + h / 2, y + h / 2, h / 2 - 5)
        c.setFillColorRGB(*MUTED)
        c.setFont("Calibri", h * 0.22)
        c.drawString(x + h + 6, y + h / 2 + h * 0.08, label.upper())
        c.setFillColorRGB(*INK)
        c.setFont("Calibri-Bold", h * 0.32)
        c.drawString(x + h + 6, y + h / 2 - h * 0.3, shown)
        c.linkURL(url, (x, y, x + w, y + h), relative=0)
        y -= h + gap


def square_crop(rel, cx, cy, side, name):
    src = prepare(rel, 4000)
    dest = CACHE / name
    with Image.open(src) as im:
        iw, ih = im.size
        s = int(ih * side)
        left = min(max(0, int(iw * cx - s / 2)), iw - s)
        top = min(max(0, int(ih * cy - s / 2)), ih - s)
        crop = im.crop((left, top, left + s, top + s))
        crop.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
        crop.save(dest, "JPEG", quality=92, progressive=False)
    return str(dest)


def aspect_crop(rel, cx, cy, hfrac, aspect, name):
    src = prepare(rel, 4000)
    dest = CACHE / name
    with Image.open(src) as im:
        iw, ih = im.size
        ch = int(ih * hfrac)
        cw = min(iw, int(ch * aspect))
        left = min(max(0, int(iw * cx - cw / 2)), iw - cw)
        top = min(max(0, int(ih * cy - ch / 2)), ih - ch)
        crop = im.crop((left, top, left + cw, top + ch))
        crop.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
        crop.save(dest, "JPEG", quality=92, progressive=False)
    return str(dest)


def panel_picture(c, path, x, y, w, h, radius=8, border=5):
    c.setFillColorRGB(*WHITE)
    c.setStrokeColorRGB(*LINE)
    c.setLineWidth(0.6)
    c.roundRect(x - border, y - border, w + border * 2, h + border * 2, radius + border, fill=1, stroke=1)
    c.saveState()
    p = c.beginPath()
    p.roundRect(x, y, w, h, radius)
    c.clipPath(p, stroke=0, fill=0)
    c.drawImage(path, x, y, w, h)
    c.restoreState()


def cover(c):
    paper(c)

    hero_x = 408
    hero = aspect_crop("images/Sharm.png", 0.53, 0.43, 0.84, (W - hero_x) / H, "cover-hero.jpg")
    c.drawImage(hero, hero_x, 0, W - hero_x, H)

    c.setFillColorRGB(*WHITE)
    c.setFont("Calibri", 9)
    c.drawRightString(W - 20, 18, "Trees, Palms And Green Area Distribution, COP27, Sharm El-Sheikh, Egypt")

    x = 44
    c.setFillColorRGB(*INK)
    c.setFont("Calibri", 12)
    c.drawString(x, H - 64, "GIS PORTFOLIO")
    c.setFont("Georgia", 50)
    c.drawString(x, H - 132, "Ashraf Ayman")
    c.setFont("Calibri", 17)
    c.setFillColorRGB(*MUTED)
    c.drawString(x, H - 160, "Senior GIS Engineer")

    c.setStrokeColorRGB(*INK)
    c.setLineWidth(0.8)
    c.line(x, H - 184, x + 72, H - 184)

    c.setFont("Calibri", 13)
    c.setFillColorRGB(*INK)
    c.drawString(x, H - 214, "GeoAI, Location Intelligence, Spatial Analysis")
    c.drawString(x, H - 232, "and Web Mapping.")

    sy0 = H - 310
    stats = (("5+", "Years experience"), ("120+", "Projects completed"))
    sx0 = x
    for i, (num, label) in enumerate(stats):
        if i:
            c.setStrokeColorRGB(*LINE)
            c.setLineWidth(0.6)
            c.line(sx0 - 18, sy0 - 18, sx0 - 18, sy0 + 26)
        c.setFillColorRGB(*INK)
        c.setFont("Segoe-Semibold", 26)
        c.drawString(sx0, sy0, num)
        c.setFillColorRGB(*MUTED)
        c.setFont("Calibri", 10)
        c.drawString(sx0, sy0 - 16, label.upper())
        w = max(
            pdfmetrics.stringWidth(num, "Segoe-Semibold", 26),
            pdfmetrics.stringWidth(label.upper(), "Calibri", 10),
        )
        sx0 += w + 36

    link_cards(c, x, 136, 290, 38, 12)


def star(c, cx, cy, outer, inner):
    import math

    p = c.beginPath()
    for k in range(10):
        rad = outer if k % 2 == 0 else inner
        a = math.pi / 2 + k * math.pi / 5
        px, py = cx + rad * math.cos(a), cy + rad * math.sin(a)
        if k == 0:
            p.moveTo(px, py)
        else:
            p.lineTo(px, py)
    p.close()
    c.setFillColorRGB(*WHITE)
    c.drawPath(p, fill=1, stroke=0)


def contents(c, number, total):
    paper(c)
    footer(c, number, total)
    c.setFillColorRGB(*INK)
    c.setFont("Georgia", 38)
    c.drawString(MARGIN, H - 74, "Selected Projects")
    c.setStrokeColorRGB(*INK)
    c.setLineWidth(0.8)
    c.line(MARGIN, H - 92, MARGIN + 72, H - 92)

    gap = 40
    col_w = (W - MARGIN * 2 - gap) / 2
    lefts = (MARGIN, MARGIN + col_w + gap)
    top = H - 140
    per_col = (len(PROJECTS) + 1) // 2
    row_h = (top - 62) / per_col
    for i, proj in enumerate(PROJECTS):
        col = 0 if i < per_col else 1
        row = i if col == 0 else i - per_col
        x = lefts[col]
        y = top - row * row_h
        c.setFont("Georgia", 19)
        c.setFillColorRGB(*ACCENT)
        c.drawString(x, y - 4, "%02d" % (i + 1))
        c.setFillColorRGB(*INK)
        c.setFont("Calibri-Bold", 15)
        c.drawString(x + 40, y if proj["meta"] else y - 5, proj["title"])
        c.setFont("Calibri", 10.5)
        c.setFillColorRGB(*MUTED)
        c.drawString(x + 40, y - 14, proj["meta"])
        c.setStrokeColorRGB(*LINE)
        c.setLineWidth(0.4)
        c.line(x, y - row_h + 24, x + col_w, y - row_h + 24)


def aspect(path):
    with Image.open(path) as im:
        return im.size[0] / im.size[1]


def fill_crop(path, target, name):
    dest = CACHE / name
    with Image.open(path) as im:
        iw, ih = im.size
        if iw / ih > target:
            cw, ch = int(ih * target), ih
        else:
            cw, ch = iw, int(iw / target)
        left, top = (iw - cw) // 2, (ih - ch) // 2
        im.crop((left, top, left + cw, top + ch)).save(dest, "JPEG", quality=90, progressive=False)
    return str(dest)


def best_layout(paths, top, area_w, area_h, gap):
    cap = 16
    ars = [aspect(p) for p in paths]
    n = len(paths)
    candidates = []

    row_h = min(area_h, (area_w - gap * (n - 1)) / sum(ars))
    row_w = row_h * sum(ars) + gap * (n - 1)
    x = MARGIN + (area_w - row_w) / 2
    row = []
    for ar in ars:
        row.append((x, top, row_h * ar, row_h))
        x += row_h * ar + gap
    candidates.append(row)

    if n == 1:
        return row

    if n == 2:
        half = (area_h - gap - cap) / 2
        candidates.append([
            (MARGIN, top, area_w, half),
            (MARGIN, top - half - gap - cap, area_w, half),
        ])
    for frac in (0.55, 0.62, 0.7):
        big_w = area_w * frac
        side_w = area_w - big_w - gap
        k = n - 1
        side_h = (area_h - (gap + cap) * (k - 1)) / k
        side = [
            (MARGIN + big_w + gap, top - j * (side_h + gap + cap), side_w, side_h)
            for j in range(k)
        ]
        candidates.append([(MARGIN, top, big_w, area_h)] + side)

    def shown(layout):
        total = 0
        smallest = 1e9
        for p, (_, _, bw, bh) in zip(paths, layout):
            dw, dh = fitted(p, bw, bh)
            total += dw * dh
            smallest = min(smallest, dw * dh)
        return total + smallest * 1.5

    return max(candidates, key=shown)


def project_page(c, index, proj, number, total):
    paper(c)
    footer(c, number, total)
    c.setFillColorRGB(*MUTED)
    c.setFont("Georgia", 12)
    c.drawString(MARGIN, H - 46, "%02d" % (index + 1))
    c.setFillColorRGB(*INK)
    c.setFont("Georgia", 24)
    c.drawString(MARGIN + 32, H - 50, proj["title"])
    tw = pdfmetrics.stringWidth(proj["title"], "Georgia", 24)
    c.setFillColorRGB(*MUTED)
    c.setFont("Calibri", 11)
    c.drawString(MARGIN + 32 + tw + 14, H - 50, proj["meta"])

    text_w = W - MARGIN * 2 - 32
    c.setFillColorRGB(*INK)
    c.setFont("Calibri", 11)
    y = H - 70
    for line in wrap(proj["text"], "Calibri", 11, text_w)[:2]:
        c.drawString(MARGIN + 32, y, line)
        y -= 14

    paths = [(prepare(item[0], crop=item[2] if len(item) > 2 else None), item[1]) for item in proj["images"]]
    n = len(paths)
    gap = 12
    top = y - 8
    bottom = 58
    area_w = W - MARGIN * 2
    area_h = top - bottom - 16

    if proj.get("layout") == "grid":
        left_w = area_w * 0.6
        right_w = area_w - left_w - gap
        row1 = min(left_w / aspect(paths[0][0]), (area_h - gap - 16) * 0.48)
        row2 = area_h - gap - 16 - row1
        low = top - row1 - gap - 16
        rx = MARGIN + left_w + gap
        cells = [
            (MARGIN, top, left_w, row1),
            (rx, top, right_w, row1),
            (MARGIN, low, left_w, row2),
            (rx, low, right_w, row2),
        ]
        for i, ((path, cap), (x, t, bw, bh)) in enumerate(zip(paths, cells)):
            filled = fill_crop(path, bw / bh, "grid-%d-%d.jpg" % (index, i))
            draw_picture(c, filled, x, t, bw, bh)
            caption(c, "%02d   %s" % (i + 1, cap), x, t - bh - 13)
        return

    if proj.get("layout") == "rows":
        cols, rows_n, cap_h = 3, 2, 16
        cw = (area_w - gap * (cols - 1)) / cols
        target = aspect(paths[0][0])
        ch = cw / target
        for i, (path, cap) in enumerate(paths):
            col, row = i % cols, i // cols
            x = MARGIN + col * (cw + gap)
            t = top - row * (ch + gap + cap_h)
            filled = fill_crop(path, target, "rows-%d-%d.jpg" % (index, i))
            draw_picture(c, filled, x, t, cw, ch)
            caption(c, "%02d   %s" % (i + 1, cap), x, t - ch - 13)
        return

    if proj.get("layout") == "top-row":
        cap_h = 16
        ars = [aspect(p) for p, _ in paths]
        n_bot = n - 1
        target = sum(ars[1:]) / n_bot
        coef = 1 / ars[0] + 1 / (n_bot * target)
        fixed = 2 * cap_h + gap - gap * (n_bot - 1) / (n_bot * target)
        group_w = min(area_w, (area_h - fixed) / coef)
        col_w = (group_w - gap * (n_bot - 1)) / n_bot
        snow_h = group_w / ars[0]
        row_h = col_w / target
        x0 = MARGIN + (area_w - group_w) / 2
        draw_picture(c, paths[0][0], x0, top, group_w, snow_h)
        caption(c, "01   " + paths[0][1], x0, top - snow_h - 13)
        row_top = top - snow_h - cap_h - gap
        cap_y = row_top - row_h - 13
        for i, (path, cap) in enumerate(paths[1:]):
            x = x0 + i * (col_w + gap)
            filled = fill_crop(path, target, "top-%d-%d.jpg" % (index, i + 1))
            draw_picture(c, filled, x, row_top, col_w, row_h)
            caption(c, "%02d   %s" % (i + 2, cap), x, cap_y)
        return

    if proj.get("layout") == "stack-left":
        big_w = area_w * 0.6
        small_w = area_w - big_w - gap
        small_h = (area_h - gap - 16) / 2
        slots = [
            (MARGIN, top, small_w, small_h),
            (MARGIN, top - small_h - gap - 16, small_w, small_h),
            (MARGIN + small_w + gap, top, big_w, area_h),
        ]
    else:
        slots = best_layout([p for p, _ in paths], top, area_w, area_h, gap)
    for i, ((path, cap), (x, t, bw, bh)) in enumerate(zip(paths, slots)):
        ox, oy, dw = draw_picture(c, path, x, t, bw, bh)
        caption(c, "%02d   %s" % (i + 1, cap), ox, oy - 13)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # total = 2 + len(PROJECTS)
    total = len(PROJECTS)
    c = canvas.Canvas(str(OUT), pagesize=(W, H))
    c.setTitle("Ashraf Ayman, GIS Portfolio")
    c.setAuthor("Ashraf Ayman")
    # cover(c)
    # c.showPage()
    # contents(c, 2, total)
    # c.showPage()
    for i, proj in enumerate(PROJECTS):
        # project_page(c, i, proj, i + 3, total)
        project_page(c, i, proj, i + 1, total)
        c.showPage()
    c.save()
    print(OUT)
    print("pages", total)


if __name__ == "__main__":
    main()
