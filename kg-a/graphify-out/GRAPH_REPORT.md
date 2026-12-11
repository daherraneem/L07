# Graph Report - kg-a  (2026-12-08)

## Corpus Check
- Corpus is ~6,876 words - fits in a single context window. You may not need a graph.

## Summary
- 38 nodes · 59 edges · 7 communities (5 shown, 2 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 12 edges (avg confidence: 0.92)
- Token cost: 65,850 input · 0 output

## Community Hubs (Navigation)
- Wikipedia Sources & Fetching
- Info Sheet & Capitals
- HTML Cell Parsing Helpers
- Area Sheet & Territories
- Workbook & Population Sheet
- Table Grid Expansion

## God Nodes (most connected - your core abstractions)
1. `Info Sheet (Country, Continent, Capital)` - 9 edges
2. `Population Sheet (Country, Population, Date)` - 7 edges
3. `Area Sheet (Country, Area_km2)` - 7 edges
4. `fetch()` - 6 edges
5. `Sources Sheet (Sheet, URL, Retrieved)` - 6 edges
6. `sheet()` - 5 edges
7. `Countries Workbook (countries.xlsx)` - 5 edges
8. `clean()` - 4 edges
9. `first_link()` - 3 edges
10. `num()` - 3 edges

## Surprising Connections (you probably didn't know these)
- `fetch()` --references--> `Wikipedia: List of countries and dependencies by area`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md
- `first_link()` --shares_data_with--> `Info Sheet (Country, Continent, Capital)`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md
- `num()` --shares_data_with--> `Area Sheet (Country, Area_km2)`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md
- `sheet()` --shares_data_with--> `Area Sheet (Country, Area_km2)`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md
- `sheet()` --shares_data_with--> `Population Sheet (Country, Population, Date)`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Workbook sheets built from four Wikipedia list pages** — graphify_out_converted_countries_22812207_sources_sheet, graphify_out_converted_countries_22812207_wikipedia_population_list, graphify_out_converted_countries_22812207_wikipedia_area_list, graphify_out_converted_countries_22812207_wikipedia_continent_list, graphify_out_converted_countries_22812207_wikipedia_capitals_list [EXTRACTED 1.00]
- **Country-keyed data tables (Population, Area, Info)** — graphify_out_converted_countries_22812207_population_sheet, graphify_out_converted_countries_22812207_area_sheet, graphify_out_converted_countries_22812207_info_sheet [EXTRACTED 1.00]

## Communities (7 total, 2 thin omitted)

### Community 1 - "Wikipedia Sources & Fetching"
Cohesion: 0.47
Nodes (6): fetch(), get(), Sources Sheet (Sheet, URL, Retrieved), Wikipedia: List of national capitals, Wikipedia: List of sovereign states and dependent territories by continent, Wikipedia: List of countries and dependencies by population

### Community 2 - "Info Sheet & Capitals"
Cohesion: 0.40
Nodes (5): sheet(), Info Sheet (Country, Continent, Capital), Entities With Missing Capital (e.g. Hong Kong, Macau, Svalbard, US minor islands), Multiple / De Facto vs De Jure Capitals, Transcontinental Entities (multi-continent, e.g. Russia, Turkey, Egypt)

### Community 3 - "HTML Cell Parsing Helpers"
Cohesion: 0.50
Nodes (4): clean(), first_link(), num(), text()

### Community 4 - "Area Sheet & Territories"
Cohesion: 0.50
Nodes (4): Antarctic Territorial Claims (Area sheet, e.g. Australian Antarctic Territory, Queen Maud Land), Area Sheet (Country, Area_km2), Dependencies and Disputed Territories (e.g. Abkhazia, Transnistria, Kosovo, Guam), Wikipedia: List of countries and dependencies by area

### Community 5 - "Workbook & Population Sheet"
Cohesion: 0.67
Nodes (3): dedupe(), Countries Workbook (countries.xlsx), Population Sheet (Country, Population, Date)

## Knowledge Gaps
- **4 isolated node(s):** `Transcontinental Entities (multi-continent, e.g. Russia, Turkey, Egypt)`, `Multiple / De Facto vs De Jure Capitals`, `Antarctic Territorial Claims (Area sheet, e.g. Australian Antarctic Territory, Queen Maud Land)`, `Entities With Missing Capital (e.g. Hong Kong, Macau, Svalbard, US minor islands)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 18 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Info Sheet (Country, Continent, Capital)` connect `Info Sheet & Capitals` to `Wikipedia Sources & Fetching`, `HTML Cell Parsing Helpers`, `Workbook & Population Sheet`?**
  _High betweenness centrality (0.184) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Info Sheet (Country, Continent, Capital)` (e.g. with `first_link()` and `sheet()`) actually correct?**
  _`Info Sheet (Country, Continent, Capital)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Transcontinental Entities (multi-continent, e.g. Russia, Turkey, Egypt)`, `Multiple / De Facto vs De Jure Capitals`, `Antarctic Territorial Claims (Area sheet, e.g. Australian Antarctic Territory, Queen Maud Land)` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Script Imports & Dependencies` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `fetch()` connect `Wikipedia Sources & Fetching` to `Script Imports & Dependencies`, `Area Sheet & Territories`?**
  _High betweenness centrality (0.131) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Population Sheet (Country, Population, Date)` (e.g. with `dedupe()` and `sheet()`) actually correct?**
  _`Population Sheet (Country, Population, Date)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `sheet()` connect `Info Sheet & Capitals` to `Script Imports & Dependencies`, `Wikipedia Sources & Fetching`, `Area Sheet & Territories`, `Workbook & Population Sheet`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._