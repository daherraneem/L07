# Graph Report - kg-b  (2026-12-08)

## Corpus Check
- Corpus is ~5,163 words - fits in a single context window. You may not need a graph.

## Summary
- 43 nodes · 83 edges · 7 communities (6 shown, 1 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 12 edges (avg confidence: 0.9)
- Token cost: 65,182 input · 0 output

## Community Hubs (Navigation)
- Script Setup & Fetching
- Laureate Parsing & Country Lookup
- Workbook Assembly & Sources
- Per-Country Counts
- Science Prizes & Notables
- Category Counts Sheet
- Laureates Sheet & Peace Prize

## God Nodes (most connected - your core abstractions)
1. `Laureates Sheet (Name, Year, Category, Country; 2000-2026)` - 11 edges
2. `main()` - 10 edges
3. `ByCategory Sheet (laureate count per prize category)` - 10 edges
4. `build_by_country()` - 9 edges
5. `build_laureates()` - 9 edges
6. `build_country_lookup()` - 8 edges
7. `nobel.xlsx Workbook` - 6 edges
8. `ByCountry Sheet (laureate counts per country)` - 6 edges
9. `clean()` - 5 edges
10. `Sources Sheet (provenance URLs and retrieval time)` - 4 edges

## Surprising Connections (you probably didn't know these)
- `build_by_country()` --rationale_for--> `Taiwan non-numeric laureate count (1-6)`  [INFERRED]
  build_nobel.py → graphify-out/converted/nobel_622da880.md
- `build_country_lookup()` --implements--> `Multi-country laureate attribution (semicolon-joined countries)`  [INFERRED]
  build_nobel.py → graphify-out/converted/nobel_622da880.md
- `build_laureates()` --references--> `Laureates Sheet (Name, Year, Category, Country; 2000-2026)`  [INFERRED]
  build_nobel.py → graphify-out/converted/nobel_622da880.md
- `build_laureates()` --references--> `Laureates without a country (blank Country cells)`  [INFERRED]
  build_nobel.py → graphify-out/converted/nobel_622da880.md
- `main()` --references--> `ByCategory Sheet (laureate count per prize category)`  [INFERRED]
  build_nobel.py → graphify-out/converted/nobel_622da880.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Workbook sheets built from Wikipedia Nobel lists** — graphify_out_converted_nobel_622da880_bycountry_sheet, graphify_out_converted_nobel_622da880_laureates_sheet, graphify_out_converted_nobel_622da880_bycategory_sheet, graphify_out_converted_nobel_622da880_sources_sheet, graphify_out_converted_nobel_622da880_wikipedia_list_of_nobel_laureates, graphify_out_converted_nobel_622da880_wikipedia_list_of_nobel_laureates_by_country [EXTRACTED 1.00]
- **Six Nobel prize categories** — graphify_out_converted_nobel_622da880_physics, graphify_out_converted_nobel_622da880_chemistry, graphify_out_converted_nobel_622da880_physiology_or_medicine, graphify_out_converted_nobel_622da880_literature, graphify_out_converted_nobel_622da880_peace, graphify_out_converted_nobel_622da880_economic_sciences [EXTRACTED 1.00]

## Communities (7 total, 1 thin omitted)

### Community 1 - "Laureate Parsing & Country Lookup"
Cohesion: 0.31
Nodes (5): build_country_lookup(), build_laureates(), clean(), link_key(), to_info_name()

### Community 2 - "Workbook Assembly & Sources"
Cohesion: 0.47
Nodes (6): add_tables(), main(), nobel.xlsx Workbook, Sources Sheet (provenance URLs and retrieval time), Wikipedia: List of Nobel laureates, Wikipedia: List of Nobel laureates by country

### Community 3 - "Per-Country Counts"
Cohesion: 0.40
Nodes (3): build_by_country(), ByCountry Sheet (laureate counts per country), United States (426 laureates, top country)

### Community 4 - "Science Prizes & Notables"
Cohesion: 0.50
Nodes (4): 2024 AI-related prizes (Hopfield, Hinton, Hassabis, Jumper, Baker), Chemistry (70 laureates), Karl Barry Sharpless (Chemistry 2001 and 2022), Physics (72 laureates)

### Community 5 - "Category Counts Sheet"
Cohesion: 0.50
Nodes (4): ByCategory Sheet (laureate count per prize category), Economic Sciences (57 laureates), Literature (27 laureates), Physiology or Medicine (66 laureates)

### Community 6 - "Laureates Sheet & Peace Prize"
Cohesion: 0.67
Nodes (4): Laureates Sheet (Name, Year, Category, Country; 2000-2026), Laureates without a country (blank Country cells), Organizational Peace laureates (UN, IAEA, IPCC, EU, WFP, ...), Peace (38 laureates, incl. organizations)

## Knowledge Gaps
- **4 isolated node(s):** `Physiology or Medicine (66 laureates)`, `Literature (27 laureates)`, `Economic Sciences (57 laureates)`, `United States (426 laureates, top country)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 12 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ByCategory Sheet (laureate count per prize category)` connect `Category Counts Sheet` to `Workbook Assembly & Sources`, `Science Prizes & Notables`, `Laureates Sheet & Peace Prize`?**
  _High betweenness centrality (0.255) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Laureates Sheet (Name, Year, Category, Country; 2000-2026)` (e.g. with `build_laureates()` and `ByCategory Sheet (laureate count per prize category)`) actually correct?**
  _`Laureates Sheet (Name, Year, Category, Country; 2000-2026)` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Physiology or Medicine (66 laureates)`, `Literature (27 laureates)`, `Economic Sciences (57 laureates)` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `main()` connect `Workbook Assembly & Sources` to `Script Setup & Fetching`, `Laureate Parsing & Country Lookup`, `Per-Country Counts`, `Category Counts Sheet`?**
  _High betweenness centrality (0.246) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `main()` (e.g. with `ByCategory Sheet (laureate count per prize category)` and `nobel.xlsx Workbook`) actually correct?**
  _`main()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Laureates Sheet (Name, Year, Category, Country; 2000-2026)` connect `Laureates Sheet & Peace Prize` to `Laureate Parsing & Country Lookup`, `Workbook Assembly & Sources`, `Per-Country Counts`, `Science Prizes & Notables`, `Category Counts Sheet`?**
  _High betweenness centrality (0.216) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ByCategory Sheet (laureate count per prize category)` (e.g. with `main()` and `Laureates Sheet (Name, Year, Category, Country; 2000-2026)`) actually correct?**
  _`ByCategory Sheet (laureate count per prize category)` has 2 INFERRED edges - model-reasoned connections that need verification._