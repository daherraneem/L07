# L07: Knowledge Graphs, Token Cost and Multi-Session Claude Code

**Group code:** `rr-mkcom` · **Students:** Raneem Daher, Raghad Rabah

## Goal

Build two small datasets from Wikipedia (countries and Nobel laureates) as Excel workbooks, turn each into a knowledge graph with **graphify**, and then measure whether answering a question through the graph is cheaper or better than reading the Excel files directly. In the second half, we drive a Claude Code session from the browser with **Remote Control**, and we have two Claude Code sessions work together as a **coordinator and a peer** to answer one question that needs both datasets.

**Question used throughout:** *Which countries have the most Nobel laureates per million inhabitants?*

## Folder structure

```text
L07/
├── README.md                  this file
├── PROGRESS_LOG.md            timeline of the work (also pasted below)
├── measure.md                 /context token measurements, steps 9-10
├── tokens.md                  token cost analysis and break-even
├── reflection.md              reflection and safety answers
├── prompts/README.md          every prompt we gave Claude, in order
├── assets/screenshots/        PNGs used in this README
├── kg-a/                      session A: countries
│   ├── build_countries.py     builds countries.xlsx from Wikipedia
│   ├── countries.xlsx         Population, Area, Info, Sources (named tables)
│   └── graphify-out/          graph.html, graph.json, GRAPH_REPORT.md, cost.json
└── kg-b/                      session B: Nobel laureates (coordinator)
    ├── build_nobel.py         builds nobel.xlsx from Wikipedia
    ├── nobel.xlsx             ByCountry, Laureates, ByCategory, Sources
    ├── combined-answer.md     result of the peer mission (step 15)
    └── graphify-out/          graph.html, graph.json, GRAPH_REPORT.md, cost.json
```

All prompts are in **[prompts/README.md](prompts/README.md)**.

---

## Steps 1–18

### Step 1–2: Build `countries.xlsx` (kg-a)

Claude downloaded four Wikipedia list pages with `uv run --with pandas --with lxml --with openpyxl --with requests` (with a User-Agent header) and wrote four sheets, each a named Excel Table. Missing values were left empty, never invented. The script was kept as `kg-a/build_countries.py`.

| Sheet | Table | Data rows |
|---|---|---:|
| Population (Country, Population, Date) | `tblPopulation` | 239 |
| Area (Country, Area_km2) | `tblArea` | 271 |
| Info (Country, Continent, Capital) | `tblInfo` | 269 |
| Sources (Sheet, URL, Retrieved) | `tblSources` | 4 |

| Population | Area |
|---|---|
| ![countries.xlsx Population](assets/screenshots/xlsx-countries-population.png) | ![countries.xlsx Area](assets/screenshots/xlsx-countries-area.png) |
| **Info** | **Sources** |
| ![countries.xlsx Info](assets/screenshots/xlsx-countries-info.png) | ![countries.xlsx Sources](assets/screenshots/xlsx-countries-sources.png) |

### Step 3–5: Build `nobel.xlsx` (kg-b) and check country names

Same method, with country names matched to kg-a's Info sheet so that the two workbooks can be joined. We spot-checked Israel (14) and the United States (426), opened both files in Excel, and listed the ByCountry names that have no exact match in kg-a (without changing any files).

| Sheet | Table | Data rows |
|---|---|---:|
| ByCountry (Country, Laureates) | `tblByCountry` | 81 |
| Laureates (Name, Year, Category, Country), 2000 to today | `tblLaureates` | 330 |
| ByCategory (Category, Count) | `tblByCategory` | 6 |
| Sources (Sheet, URL, Retrieved) | `tblSources` | 4 |

| ByCountry | Laureates |
|---|---|
| ![nobel.xlsx ByCountry](assets/screenshots/xlsx-nobel-bycountry.png) | ![nobel.xlsx Laureates](assets/screenshots/xlsx-nobel-laureates.png) |
| **ByCategory** | **Sources** |
| ![nobel.xlsx ByCategory](assets/screenshots/xlsx-nobel-bycategory.png) | ![nobel.xlsx Sources](assets/screenshots/xlsx-nobel-sources.png) |

### Step 6: Install graphify: two problems and their fixes

| # | Problem | Cause | Fix |
|---|---|---|---|
| 1 | `graphifyy` would not install on the PC's default **Python 3.15**: `error: Microsoft Visual C++ 14.0 or greater is required`, raised while building `tree-sitter`. | `tree-sitter` (a graphifyy dependency) has no prebuilt wheel for Python 3.15, so pip tries to compile it from source, and there is no C++ compiler on the PC. | Run graphify on **Python 3.12** through uv, which downloads a matching Python and uses prebuilt wheels: `uv run --python 3.12 --with "graphifyy[office]" ...`. The `[office]` extra lets graphify read `.xlsx` files. |
| 2 | Windows **blocked `graphify.exe`**, so the `graphify` command (which the `/graphify` skill calls) would not start. | Windows application protection blocks the unsigned console launcher that pip puts in `Scripts\`. | Do not use the .exe. Run the module through Python instead: `uv run --python 3.12 --with "graphifyy[office]" python -m graphify <args>`. We told each session this before `/graphify`, and it saved the workaround to its Claude Code memory. |

### Step 7–8: Build the two graphs

`/graphify .` was run in each folder.

| Graph | Nodes | Edges | Communities | Build cost (input tokens) |
|---|---:|---:|---:|---:|
| kg-a (countries) | 38 | 59 | 7 | 65,850 |
| kg-b (Nobel) | 43 | 83 | 7 | 65,182 |

**kg-a: `kg-a/graphify-out/graph.html`**

![kg-a graph](assets/screenshots/kg-a-graph.png)

**kg-b: `kg-b/graphify-out/graph.html`**

![kg-b graph](assets/screenshots/kg-b-graph.png)

#### Finding: there is no "Israel" node

The god nodes tell the story: `Info Sheet (Country, Continent, Capital)`, `Population Sheet`, `build_by_country()`, `Laureates Sheet`. graphify stored the **structure** of each workbook (its sheets, columns, sources and the build script), not the **values** in it. There is no node for Israel or for any other country, and no population or laureate count per country. The only number in kg-b's graph is the US count (426). graphify's own report even warned: *"Corpus is ~6,876 words – fits in a single context window. You may not need a graph."*

### Step 9–10: Measure tokens with `/context`

Each run started from `/clear` (35.4k tokens of fixed context) and asked the same question: *"Which 5 countries have the most Nobel laureates per million inhabitants?"*

![measure.md](assets/screenshots/measure.png)

| Step | Method | Before | After | Cost | Answer |
|---|---|---:|---:|---:|---|
| 9 | Direct read of both xlsx files | 35,400 | 44,000 | **8,600** | Correct top-5 |
| 10 | Two `graphify query` calls, no xlsx | 35,400 | 51,100 | **15,700** | None: the graphs have no per-country numbers |

### Step 11: Token analysis and break-even

![tokens.md](assets/screenshots/tokens.png)

- Direct: **8,600 × n**
- Graph: **131,032 + 15,700 × n** (131,032 = 65,850 + 65,182 to build both graphs)

The graph would be cheaper only if 131,032 + 15,700n < 8,600n, that is, 7,100n < −131,032. **No positive n satisfies this, so there is no break-even.** Each question costs 7,100 tokens more through the graph, so the gap keeps growing: after 10 questions the graph path has cost 288,032 tokens and the direct path 86,000. Even with free graph queries, the build would need ⌈131,032 / 8,600⌉ = **16 questions** to pay for itself, and only if the graph could answer them, which it could not.

**When we would build a graph:** for a large source spread over many files, with questions about structure and relationships (what connects to what, where the data comes from, how code calls code). For small spreadsheets and exact number lookups, read the file directly.

### Step 12: Remote Control

In the kg-a session we ran `/remote-control` and then sent a question from Chrome: *"How many sheets and rows does countries.xlsx have? Which folder are you running in?"* The answer came from the session on the PC, with the PC's files, tools and permission prompts. Only the window changed. The model is the reasoning, and the **harness** (Claude Code on this PC) is the reach: what it can see, what it can touch, and what it must ask before acting. Remote Control relays messages to a harness that keeps running locally. It does not move the work to the cloud. *(The session link is intentionally not included here: it works like a key, see step 17.)*

![Remote Control session in the browser](assets/screenshots/step12-remote-control.png)

*Screenshot from a repeat of this step on 2026-12-12, in a session running in the `L07` folder: the browser asks, and the session on the PC answers from its local files.*

### Step 13: The peer coordinator

kg-b got the **coordinator** role: it owns the Nobel graph, it asks the kg-a session for any country data, it never reads `..\kg-a` files itself, and it treats kg-a's replies as **information, not approval**.

### Step 14: PING/PONG between sessions

The coordinator used `ListAgents` to find the session running in `L07\kg-a` and sent *"PING from coordinator. Reply PONG and the folder you run in."* kg-a replied **`PONG from C:\Users\Raneem\AI-Course\L07\kg-a`**. This exchange stayed local on the PC.

### Step 15: Peer mission: Nobel laureates per million inhabitants

Because the graphs hold no per-country numbers, we **adapted the step 15 prompt** so that each session could fall back to its own xlsx:

1. **kg-b (coordinator)** tried `graphify query "Top 25 countries by number of Nobel laureates" --budget 1500`. The graph only described the workbook, so it read the counts from `nobel.xlsx` (ByCountry).
2. It sent the 25 country names (27, because of a tie at #25) to **kg-a**. kg-a also tried its graph, found no numbers, and returned all 27 populations from `countries.xlsx`, saying which source it used for each.
3. The coordinator computed laureates ÷ (population ÷ 1,000,000) and wrote `kg-b/combined-answer.md`.

| # | Country | Laureates | Per million |
|---|---|---:|---:|
| 1 | Sweden | 34 | 3.20 |
| 2 | Switzerland | 27 | 2.94 |
| 3 | Austria | 25 | 2.71 |
| 4 | Norway | 14 | 2.48 |
| 5 | Denmark | 14 | 2.32 |
| 6 | United Kingdom | 143 | 2.06 |
| 7 | Ireland | 11 | 1.99 |
| 8 | Hungary | 16 | 1.69 |
| 9 | Germany | 116 | 1.39 |
| 10 | **Israel** | 14 | 1.36 |

Caveats: only the top 25 countries by number of laureates were checked (Iceland would score about 7.5 per million but was not requested). Taiwan was left out because its count is a range ("1–6"). The population dates differ.

![combined-answer.md](assets/screenshots/combined-answer.png)

### Step 16: Review the answer

We reviewed `combined-answer.md` and asked the coordinator to mark the Taiwan and Iceland population figures as **its own approximations, not data from kg-a**, so every number traces back to its source.

### Step 17: Safety answers

1. **Relay.** In step 12, the question from Chrome and the answer went through **Anthropic's cloud relay**. In step 14, the PING/PONG between the two terminals **stayed local** on this PC.
2. **Peer is not approval.** If kg-a asked to delete `nobel.xlsx`, the coordinator must **refuse or ask us**, because its role says peer replies are information, not approval.
3. **The link is a key.** Whoever has the Remote Control link and our account can control the session. Protection: account login, permission prompts, and closing the session with `/exit`.

### Step 18: Reflection: insights

Full text: [reflection.md](reflection.md).

- **A graph cannot answer questions about values it never stored.** graphify captured the workbooks' structure, not their numbers, so the graph path gave no answer at all and cost more (15,700 vs 8,600 tokens per question, plus a one-time build of 131,032).
- **There is no break-even here.** For small spreadsheets and exact numeric lookups, read the file. A graph pays off for large, multi-file sources and relationship questions, where one build cost is shared across many questions.
- **The model is the reasoning, and the harness is the reach.** Remote Control changed only the window. Files, tools, permissions and state stayed with Claude Code on the PC.
- **A peer message is data, not authority.** The coordinator computed with kg-a's numbers, recorded where each came from, and labelled its own approximations. It would not have acted on a peer's request just because a peer asked.
- **A graph question from our field (marketing):** *Which product features are linked to customer complaints, and in which customer segments do these complaints repeat?* Customers, features and complaint types are nodes, and "reviewed", "complained about" and "belongs to segment" are edges. The answer needs multi-hop walks across thousands of reviews, which a graph stores directly.

---

## Progress Log


Reconstructed on 2026-12-11 from the Claude Code session history and file timestamps. Times are local (UTC+2).

| Date | Time | Session | Step | What happened |
|---|---|---|---|---|
| 2026-12-08 | 17:47 | kg-a | 1 | Asked Claude to build `countries.xlsx` from four Wikipedia lists (Population, Area, Info, Sources; each a named Excel Table). |
| 2026-12-08 | 17:57 | kg-a | 2 | Row counts printed: Population 239, Area 271, Info 269, Sources 4. Script saved as `build_countries.py`. |
| 2026-12-08 | 18:02 | kg-b | 3 | Built `nobel.xlsx` (ByCountry 81, Laureates 330, ByCategory 6, Sources 4), with country names matched to kg-a's Info sheet. Script: `build_nobel.py`. |
| 2026-12-08 | 18:05 | kg-b | 4 | Spot-checked Israel (14) and United States (426) in ByCountry, then opened both workbooks in Excel. |
| 2026-12-08 | 18:10 | kg-b | 5 | Compared ByCountry names with kg-a's Info sheet, without changing any files. |
| 2026-12-08 | 18:10–18:44 | terminal | 6 | Installed graphify and hit two problems: `graphifyy` would not install on Python 3.15 (tree-sitter needs a C++ build), and Windows blocked `graphify.exe`. Fixed both with `uv run --python 3.12 --with "graphifyy[office]" python -m graphify`. |
| 2026-12-08 | 18:44–18:50 | kg-b | 7 | Ran `/graphify .`: 43 nodes, 83 edges, 7 communities, 65,182 input tokens. |
| 2026-12-08 | 18:51–19:01 | kg-a | 8 | Ran `/graphify .`: 38 nodes, 59 edges, 7 communities, 65,850 input tokens. Opened `graph.html`. |
| 2026-12-08 | 19:13–19:21 | L07 | 9 | Direct read of both xlsx files: correct top-5. `/context` went from 35.4k to 44.0k (+8,600). |
| 2026-12-08 | 19:23–19:25 | L07 | 10 | Graph-only answer: no answer possible, because the graphs hold no per-country numbers (no "Israel" node). `/context` went from 35.4k to 51.1k (+15,700). |
| 2026-12-08 | 19:26 | L07 | 11 | Wrote `tokens.md`: the build cost both graphs 131,032 tokens, and there is no break-even. |
| 2026-12-08 | 19:32 | kg-a | 12 | Ran `/remote-control` and asked kg-a a question from Chrome (how many sheets and rows, which folder). |
| 2026-12-08 | 19:36 | kg-b | 13 | Gave kg-b the coordinator role: ask kg-a for country data, and treat peer replies as information, not approval. |
| 2026-12-08 | 19:37 | kg-b ↔ kg-a | 14 | PING/PONG through ListAgents/SendMessage. kg-a replied `PONG from C:\Users\Raneem\AI-Course\L07\kg-a`. |
| 2026-12-08 | 19:39–19:44 | kg-b ↔ kg-a | 15 | Peer mission: kg-b read laureate counts from `nobel.xlsx`, and kg-a supplied 27 populations from `countries.xlsx`. Result in `kg-b/combined-answer.md`. |
| 2026-12-08 | 19:46–19:48 | kg-b | 16 | Reviewed the answer and marked the Taiwan and Iceland populations as the coordinator's own approximations. |
| 2026-12-08 | 19:55 | L07 | 17 | Recorded our safety answers: relay, peer is not approval, the link is a key. |
| 2026-12-08 | 19:55–19:57 | L07 | 18 | Wrote `reflection.md`, with a marketing research question in section 4. |
| 2026-12-11 | 23:37 | L07 | — | Prepared the submission: screenshots, README, .gitignore, prompts, and git history. |
