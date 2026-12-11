import sys, re, json, datetime as dt, pathlib, urllib.parse, requests
import lxml.html as LH
from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

OUT = pathlib.Path(sys.argv[1])
H = {"User-Agent": "CountriesWorkbookBuilder/1.0 (educational script; python-requests)"}
WIKI = "https://en.wikipedia.org/wiki/"
P_POP = "List_of_countries_and_dependencies_by_population"
P_AREA = "List_of_countries_and_dependencies_by_area"
P_CONT = "List_of_sovereign_states_and_dependent_territories_by_continent"
P_CAP = "List_of_national_capitals"
TODAY = dt.date.today()

import time
def get(url, **kw):
    for attempt in range(6):
        r = requests.get(url, headers=H, timeout=60, **kw)
        if r.status_code != 429: r.raise_for_status(); time.sleep(1); return r
        wait = int(r.headers.get("Retry-After", 0) or 0) or 10 * (attempt + 1)
        print(f"429 from Wikipedia, waiting {wait}s"); time.sleep(wait)
    r.raise_for_status()

def fetch(p):
    return LH.fromstring(get(WIKI + p).text)

def clean(s):
    s = re.sub(r"\[[^\]]*\]", "", s or "")          # footnote markers
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()

def text(el):
    for sup in el.xpath(".//sup|.//span[contains(@style,'display:none')]|.//style"):
        sup.drop_tree()
    return clean(el.text_content())

def first_link(td):
    for a in td.xpath(".//a[@href]"):
        h = a.get("href")
        if "/wiki/" in h and not re.search(r"/wiki/(File|Template|Help|Wikipedia|Special):", h):
            return urllib.parse.unquote(h.split("/wiki/")[1].split("#")[0]).replace("_", " "), clean(a.text_content())
    return None, None

def grid(table):
    """Expand rowspan/colspan into a list of rows of <td>/<th> elements."""
    rows, pending = [], {}
    for tr in table.xpath("./tr|./tbody/tr|./thead/tr"):
        row, col = [], 0
        cells = tr.xpath("./td|./th")
        it = iter(cells)
        while True:
            if col in pending:
                el, left = pending[col]
                row.append(el)
                if left > 1: pending[col] = (el, left - 1)
                else: del pending[col]
                col += 1; continue
            c = next(it, None)
            if c is None:
                if any(k >= col for k in pending): col += 1; continue
                break
            span = int(c.get("colspan", 1) or 1); rs = int(c.get("rowspan", 1) or 1)
            for _ in range(span):
                row.append(c)
                if rs > 1: pending[col] = (c, rs - 1)
                col += 1
        rows.append((tr, row))
    return rows

def num(s):
    s = clean(s).split("(")[0].replace(",", "").strip()
    return float(s) if re.fullmatch(r"\d+(\.\d+)?", s) else None

# ---------- download ----------
docs = {p: fetch(p) for p in (P_POP, P_AREA, P_CONT, P_CAP)}
retrieved = TODAY.isoformat()

# ---------- parse ----------
pop = []   # (title, display, population, date)
t = docs[P_POP].xpath("//table[contains(@class,'wikitable')]")[0]
for tr, r in grid(t)[1:]:
    if len(r) < 4: continue
    title, disp = first_link(r[0])
    name = disp or text(r[0])
    if name in ("World",) or not name: continue
    v = num(text(r[1])); v = int(v) if v is not None else None
    d = None
    sv = r[3].xpath(".//*[@data-sort-value]")
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", sv[0].get("data-sort-value")) if sv else None
    if m: d = dt.date(*map(int, m.groups()))
    if title: title = re.sub(r"^Demographics of (the )?", "", title)
    pop.append((title or name, name, v, d))

area = []
t = docs[P_AREA].xpath("//table[contains(@class,'wikitable')]")[0]
skip_area = {"Earth", "Antarctica"}
for tr, r in grid(t)[1:]:
    if len(r) < 3 or tr.xpath("./th"): continue
    title, disp = first_link(r[1])
    name = disp or text(r[1])
    if not name or name in skip_area: continue
    area.append((title or name, name, num(text(r[2]))))

cont = {}   # title -> (display, [continents])
for t in docs[P_CONT].xpath("//table[contains(@class,'wikitable')]"):
    h = t.xpath("preceding::*[self::h2][1]")
    c = clean(h[0].text_content()) if h else None
    if c not in ("Africa", "Asia", "Europe", "North America", "Oceania", "South America", "Antarctica"):
        continue
    for tr, r in grid(t)[1:]:
        if not r or tr.get("style", "").lower().startswith("background"): continue
        cell = r[0]
        raw = text(cell)
        if not raw or "→" in raw or "↓" in raw: continue
        title, disp = first_link(cell)
        if not title: continue
        d, cs = cont.setdefault(title, (disp, []))
        if c not in cs: cs.append(c)
# The "Antarctica" section lists sub-Antarctic islands of countries on other continents;
# keep Antarctica only for entities that have no other continent.
for k, (d, cs) in cont.items():
    if len(cs) > 1 and "Antarctica" in cs: cs.remove("Antarctica")

caps = {}   # title -> (display, [capitals])
t = docs[P_CAP].xpath("//table[contains(@class,'wikitable')]")[0]
for tr, r in grid(t)[1:]:
    if len(r) < 2: continue
    title, disp = first_link(r[1])
    city = text(r[0].__copy__())
    if not title or not city: continue
    d, cs = caps.setdefault(title, (disp, []))
    if city not in cs: cs.append(city)

# ---------- resolve redirects so the same article = same country ----------
titles = {x[0] for x in pop} | {x[0] for x in area} | set(cont) | set(caps)
canon = {}
tl = sorted(titles)
for i in range(0, len(tl), 50):
    chunk = tl[i:i+50]
    r = get("https://en.wikipedia.org/w/api.php", params={
        "action": "query", "titles": "|".join(chunk), "redirects": 1, "format": "json"}).json()
    q = r.get("query", {})
    norm = {n["from"]: n["to"] for n in q.get("normalized", [])}
    red = {n["from"]: n["to"] for n in q.get("redirects", [])}
    for ti in chunk:
        x = norm.get(ti, ti); canon[ti] = red.get(x, x)
ALIAS = {"Bailiwick of Guernsey": "Guernsey", "Bailiwick of Jersey": "Jersey"}
K = lambda ti: ALIAS.get(canon.get(ti, ti), canon.get(ti, ti))

# One English display name per article: population page first, then area, continent, capitals.
NAME = {}
for src in ([(a, b) for a, b, *_ in pop], [(a, b) for a, b, _ in area],
            [(k, re.sub(r"\s*\(.*\)$", "", K(k))) for k in list(cont) + list(caps)]):
    for ti, disp in src:
        NAME.setdefault(K(ti), disp)

# ---------- workbook ----------
wb = Workbook(); wb.remove(wb.active)
FONT = Font(name="Arial"); HFONT = Font(name="Arial", bold=True)

def sheet(name, tbl, headers, rows, fmts={}, widths=None):
    ws = wb.create_sheet(name)
    ws.append(headers)
    for row in rows: ws.append(list(row))
    for row in ws.iter_rows():
        for c in row:
            c.font = HFONT if c.row == 1 else FONT
            if c.row > 1 and c.column in fmts: c.number_format = fmts[c.column]
    for i, h in enumerate(headers, 1):
        w = max([len(str(h))] + [len(str(r[i-1])) for r in rows if r[i-1] is not None])
        ws.column_dimensions[get_column_letter(i)].width = min(max(w + 3, 10), 70)
    ref = f"A1:{get_column_letter(len(headers))}{len(rows)+1}"
    tb = Table(displayName=tbl, ref=ref)
    tb.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tb); ws.freeze_panes = "A2"
    return len(rows)

def dedupe(rows):
    seen, out = set(), []
    for r in rows:
        if r[0] in seen: continue
        seen.add(r[0]); out.append(r)
    return out

pop_rows = dedupe([(NAME[K(t)], v, d) for t, _, v, d in pop])
area_rows = dedupe([(NAME[K(t)], a) for t, _, a in area])
capk = {K(t): v[1] for t, v in caps.items()}
info_rows = sorted({(NAME[K(t)], "; ".join(v[1]), "; ".join(capk.get(K(t), [])) or None)
                    for t, v in cont.items()})
info_rows = dedupe(info_rows)
src_rows = [("Population", WIKI + P_POP, TODAY), ("Area", WIKI + P_AREA, TODAY),
            ("Info", WIKI + P_CONT, TODAY), ("Info", WIKI + P_CAP, TODAY)]

counts = {
  "Population": sheet("Population", "tblPopulation", ["Country", "Population", "Date"], pop_rows, {2: "#,##0", 3: "yyyy-mm-dd"}),
  "Area": sheet("Area", "tblArea", ["Country", "Area_km2"], area_rows, {2: "#,##0.##"}),
  "Info": sheet("Info", "tblInfo", ["Country", "Continent", "Capital"], info_rows),
  "Sources": sheet("Sources", "tblSources", ["Sheet", "URL", "Retrieved"], src_rows, {3: "yyyy-mm-dd"}),
}
wb.save(OUT)
# diagnostics
miss = lambda rows, i: [r[0] for r in rows if r[i] is None]
print("missing population:", miss(pop_rows, 1)); print("missing date:", miss(pop_rows, 2))
print("missing area:", miss(area_rows, 1)); print("missing capital:", miss(info_rows, 2))
for k, v in counts.items(): print(f"{k}: {v} rows")
