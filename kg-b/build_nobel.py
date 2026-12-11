"""Build nobel.xlsx from Wikipedia.

Run: uv run --with pandas --with lxml --with openpyxl --with requests python build_nobel.py
"""
import io
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

import lxml.html as LH
import pandas as pd
import requests
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = Path(__file__).resolve().parent
OUT = HERE / "nobel.xlsx"
COUNTRIES_XLSX = HERE.parent / "kg-a" / "countries.xlsx"
HEADERS = {"User-Agent": "nobel-xlsx-builder/1.0 (educational script; python-requests)"}
URL_BY_COUNTRY = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates_by_country"
URL_LAUREATES = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates"
MIN_YEAR = 2000

CATEGORIES = ["Physics", "Chemistry", "Physiology or Medicine", "Literature", "Peace", "Economic Sciences"]

# Wikipedia name -> name used in kg-a/countries.xlsx (Info sheet).
# Keys cover both the summary table names and the per-country section headings.
COUNTRY_MAP = {
    "Russia/ USSR": "Russia",
    "Russia/USSR": "Russia",
    "Russia and Soviet Union": "Russia",
    "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste",
    "China, People's Republic of": "China",
    "China, Republic of": "Taiwan",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Myanmar (Burma)": "Myanmar",
}


def fetch(url):
    r = requests.get(url, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return r.text


def clean(text):
    text = re.sub(r"\[[^\]]*\]", "", text)  # footnote markers
    return re.sub(r"\s+", " ", text).strip()


def link_key(a):
    href = a.get("href", "")
    return unquote(href.rsplit("/wiki/", 1)[-1]).replace("_", " ").split("#")[0]


def to_info_name(name, info):
    name = COUNTRY_MAP.get(name, name)
    return name if name in info else None


def build_by_country(html, info):
    tables = pd.read_html(io.StringIO(html))
    t = next(t for t in tables if "Country" in t.columns and t.shape[0] > 50)
    t.columns = ["Country", "Raw"]
    t = t.dropna(how="all")
    rows, dropped = [], []
    for country, raw in zip(t["Country"], t["Raw"]):
        country, raw = clean(str(country)), clean(str(raw))
        name = to_info_name(country, info)
        if name is None:
            dropped.append(f"{country} ({raw})")
            continue
        m = re.fullmatch(r"(\d+)(?: \(\d+\))?", raw)
        # Use the number only when the source states a single number; otherwise keep the source text.
        rows.append({"Country": name, "Laureates": int(m.group(1)) if m else raw})
    df = pd.DataFrame(rows)
    if df["Country"].duplicated().any():
        raise SystemExit(f"Duplicate countries after mapping: {df[df.Country.duplicated()]}")
    return df, dropped


def build_country_lookup(html, info):
    """Map wiki link key -> set of countries, from the per-country sections."""
    doc = LH.fromstring(html)
    lookup, unmapped = {}, []
    for h3 in doc.xpath("//h3"):
        section = clean(h3.text_content())
        start = h3.getparent() if h3.getparent().tag == "div" and "mw-heading" in h3.getparent().get("class", "") else h3
        country = to_info_name(section, info)
        if country is None:
            unmapped.append(section)
        node = start.getnext()
        while node is not None:
            if node.xpath("self::h2|self::h3|.//h2|.//h3"):
                break
            for li in node.xpath(".//li"):
                a = next((a for a in li.xpath(".//a[@href]") if not a.xpath("ancestor::sup")), None)
                if a is not None and country:
                    lookup.setdefault(link_key(a), set()).add(country)
            node = node.getnext()
    return lookup, unmapped


def build_laureates(html, lookup):
    doc = LH.fromstring(html)
    table = doc.xpath("//table[contains(@class,'wikitable')]")[0]
    header = [clean(th.text_content()) for th in table.xpath(".//tr[1]/th")]
    squash = lambda s: re.sub(r"\s+", "", s).lower()
    cats = [next(c for c in CATEGORIES if squash(h).startswith(squash(c))) for h in header[1:]]
    rows, no_country = [], []
    for tr in table.xpath(".//tr[position()>1]"):
        th = tr.xpath("./th")
        if not th:
            continue
        m = re.match(r"\d{4}", clean(th[0].text_content()))
        if not m or int(m.group()) < MIN_YEAR:
            continue
        year = int(m.group())
        for cat, td in zip(cats, tr.xpath("./td")):
            cell_html = LH.tostring(td, encoding="unicode")
            for seg in re.split(r";\s*<br[^>]*>", cell_html):
                frag = LH.fragment_fromstring(seg, create_parent="div")
                name = clean(frag.text_content()).strip(" ;")
                name = re.sub(r"\s*\(\d\)$", "", name)  # "(2)" = second prize marker
                if not name or name in {"—", "–", "-"} or name.lower().startswith(("not awarded", "none")):
                    continue
                a = next((a for a in frag.xpath(".//a[@href]") if not a.xpath("ancestor::sup")), None)
                countries = sorted(lookup.get(link_key(a), set())) if a is not None else []
                if not countries:
                    no_country.append(f"{year} {cat}: {name}")
                rows.append({"Name": name, "Year": year, "Category": cat,
                             "Country": "; ".join(countries) or None})
    return pd.DataFrame(rows), no_country


def add_tables(path, specs):
    wb = load_workbook(path)
    for sheet, tname in specs:
        ws = wb[sheet]
        ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"
        tbl = Table(displayName=tname, ref=ref)
        tbl.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(tbl)
        for col in ws.columns:
            width = max(len(str(c.value)) if c.value is not None else 0 for c in col)
            ws.column_dimensions[col[0].column_letter].width = min(max(width + 2, 10), 60)
        ws.freeze_panes = "A2"
    wb.save(path)


def main():
    info = set(pd.read_excel(COUNTRIES_XLSX, sheet_name="Info")["Country"].dropna())
    retrieved = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    html_country = fetch(URL_BY_COUNTRY)
    html_laureates = fetch(URL_LAUREATES)

    by_country, dropped = build_by_country(html_country, info)
    lookup, unmapped_sections = build_country_lookup(html_country, info)
    laureates, no_country = build_laureates(html_laureates, lookup)
    by_category = (laureates.groupby("Category").size()
                   .reindex(CATEGORIES).dropna().astype(int)
                   .rename("Count").reset_index())
    sources = pd.DataFrame([
        {"Sheet": "ByCountry", "URL": URL_BY_COUNTRY, "Retrieved": retrieved},
        {"Sheet": "Laureates", "URL": URL_LAUREATES, "Retrieved": retrieved},
        {"Sheet": "Laureates", "URL": URL_BY_COUNTRY, "Retrieved": retrieved},
        {"Sheet": "ByCategory", "URL": URL_LAUREATES, "Retrieved": retrieved},
    ])

    sheets = {"ByCountry": by_country, "Laureates": laureates,
              "ByCategory": by_category, "Sources": sources}
    with pd.ExcelWriter(OUT, engine="openpyxl") as xw:
        for name, df in sheets.items():
            df.to_excel(xw, sheet_name=name, index=False)
    add_tables(OUT, [("ByCountry", "tblByCountry"), ("Laureates", "tblLaureates"),
                     ("ByCategory", "tblByCategory"), ("Sources", "tblSources")])

    bad = set(laureates["Country"].dropna().str.split("; ").explode()) - info
    assert not bad and set(by_country["Country"]) <= info, bad

    print(f"Wrote {OUT}")
    for name, df in sheets.items():
        print(f"  {name}: {len(df)} rows")
    print("Dropped from ByCountry (no match in countries.xlsx):", dropped or "none")
    print("Country sections not matched:", unmapped_sections or "none")
    print(f"Laureates without a country ({len(no_country)}):")
    for x in no_country:
        print("   ", x)
    nonnum = by_country[~by_country["Laureates"].apply(lambda v: isinstance(v, int))]
    if len(nonnum):
        print("Non-numeric counts kept as source text:", nonnum.to_dict("records"))


if __name__ == "__main__":
    main()
