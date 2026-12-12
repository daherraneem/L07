# Nobel laureates per million inhabitants: top 10

Question: which 10 countries have the most Nobel laureates per million inhabitants?
Method: laureates / (population / 1,000,000), worked out for the 25 countries with the most laureates (27 because of a tie at #25).

**Scope:** this ranks only those 27 countries. Small countries with few laureates score higher; see "Addendum: all countries" at the end.

## Top 10 (of the 27 checked)

| # | Country | Laureates | Population | Laureates per million | Population date |
|---|---|---:|---:|---:|---|
| 1 | Sweden | 34 | 10,623,148 | 3.20 | 2026-10-31 |
| 2 | Switzerland | 27 | 9,175,991 | 2.94 | 2026-09-30 |
| 3 | Austria | 25 | 9,228,795 | 2.71 | 2026-10-01 |
| 4 | Norway | 14 | 5,646,598 | 2.48 | 2026-10-30 |
| 5 | Denmark | 14 | 6,044,001 | 2.32 | 2026-10-01 |
| 6 | United Kingdom | 143 | 69,487,000 | 2.06 | 2025-06-30 |
| 7 | Ireland | 11 | 5,525,600 | 1.99 | 2026-04-01 |
| 8 | Hungary | 16 | 9,488,428 | 1.69 | 2026-01-01 |
| 9 | Germany | 116 | 83,298,787 | 1.39 | 2026-06-30 |
| 10 | Israel | 14 | 10,310,300 | 1.36 | 2026-10-31 |

## All 27 countries checked

| # | Country | Laureates | Population | Laureates per million | Population date |
|---|---|---:|---:|---:|---|
| 1 | Sweden | 34 | 10,623,148 | 3.20 | 2026-10-31 |
| 2 | Switzerland | 27 | 9,175,991 | 2.94 | 2026-09-30 |
| 3 | Austria | 25 | 9,228,795 | 2.71 | 2026-10-01 |
| 4 | Norway | 14 | 5,646,598 | 2.48 | 2026-10-30 |
| 5 | Denmark | 14 | 6,044,001 | 2.32 | 2026-10-01 |
| 6 | United Kingdom | 143 | 69,487,000 | 2.06 | 2025-06-30 |
| 7 | Ireland | 11 | 5,525,600 | 1.99 | 2026-04-01 |
| 8 | Hungary | 16 | 9,488,428 | 1.69 | 2026-01-01 |
| 9 | Germany | 116 | 83,298,787 | 1.39 | 2026-06-30 |
| 10 | Israel | 14 | 10,310,300 | 1.36 | 2026-10-31 |
| 11 | United States | 426 | 341,784,857 | 1.25 | 2025-07-01 |
| 12 | Netherlands | 22 | 18,192,693 | 1.21 | 2026-09-30 |
| 13 | France | 78 | 69,081,996 | 1.13 | 2026-01-01 |
| 14 | Belgium | 12 | 11,956,868 | 1.00 | 2026-10-01 |
| 15 | Canada | 30 | 41,798,407 | 0.72 | 2026-07-01 |
| 16 | Belarus | 6 | 9,056,080 | 0.66 | 2026-01-01 |
| 17 | Czech Republic | 6 | 10,903,655 | 0.55 | 2026-06-30 |
| 18 | Australia | 15 | 27,921,150 | 0.54 | 2026-03-31 |
| 19 | Poland | 19 | 37,212,000 | 0.51 | 2026-09-30 |
| 20 | Italy | 21 | 58,946,570 | 0.36 | 2026-08-31 |
| 21 | Japan | 34 | 122,430,000 | 0.28 | 2026-11-01 |
| 22 | Ukraine | 7 | 28,500,000 | 0.25 | 2026-07-01 |
| 23 | Russia | 30 | 146,028,325 | 0.21 | 2025-01-01 |
| 24 | South Africa | 12 | 63,522,380 | 0.19 | 2026-06-30 |
| 25 | Spain | 8 | 49,935,642 | 0.16 | 2026-10-01 |
| 26 | Egypt | 6 | 108,613,296 | 0.06 | 2026-01-01 |
| 27 | India | 13 | 1,429,404,000 | 0.01 | 2026-07-01 |

## Where each number came from

| Data | Given by | Source | Graph used? |
|---|---|---|---|
| Laureate counts | coordinator (this session, kg-b) | `nobel.xlsx`, ByCountry sheet (from Wikipedia "List of Nobel laureates by country") | No. `graphify query "Top 25 countries by number of Nobel laureates" --budget 1500` was run, but the graph only describes the workbook's structure. Its only per-country count is the US (426), so all counts were read from the xlsx. |
| Populations | kg-a session (kg-a-e5) | `countries.xlsx` in kg-a's folder, Population sheet (from Wikipedia "List of countries and dependencies by population", retrieved 2026-12-08) | No. kg-a ran graphify query, but its 38-node graph holds no per-country numbers, so it read all 27 from the xlsx. |

The coordinator did not read any files in kg-a. The population figures are as kg-a reported them.

## Missing data and caveats

- **Populations:** none missing. kg-a found all 27 countries.
- **Taiwan:** its laureate count in `nobel.xlsx` is "1–6" rather than a number, so it was left out. Even at 6 it would only tie at #25. With a population of about 23 million (the coordinator's own approximation, not data from kg-a) it would score at most about 0.26 per million, so it cannot reach the top 10.
- **Tie at #25:** Belarus, Czech Republic and Egypt each have 6 laureates, so all three were included, giving 27 countries.
- **Countries outside the top 25 by count:** these were not checked. A small country with only a few laureates could still have a high per-million figure. Iceland, for example, has 3 laureates and about 0.4 million people (the coordinator's own approximation, not data from kg-a), which would be roughly 7.5 per million. Its population was not requested, so it is not in this table.
- **Multiple countries per laureate:** a laureate linked to several countries is counted for each one, following the source page. The workbook's Laureates sheet covers 2000–2026, while the ByCountry counts come from the full list.
- **Population dates:** the figures have different dates (2025-01-01 to 2026-11-01).

## Addendum: all countries (red-team review, 2026-12-12)

Not part of the peer mission: a later review in the L07 folder read both workbooks directly and ranked all 80 countries with a numeric laureate count.

| # | Country | Laureates | Population | Per million |
|---|---|---:|---:|---:|
| 1 | Faroe Islands (territory of Denmark) | 1 | 55,616 | 17.98 |
| 2 | Saint Lucia | 2 | 184,100 | 10.86 |
| 3 | Iceland | 3 | 397,710 | 7.54 |
| 4 | Sweden | 34 | 10,623,148 | 3.20 |
| 5 | Switzerland | 27 | 9,175,991 | 2.94 |
| 6 | Luxembourg | 2 | 690,959 | 2.89 |
| 7 | Austria | 25 | 9,228,795 | 2.71 |
| 8 | Norway | 14 | 5,646,598 | 2.48 |
| 9 | Denmark | 14 | 6,044,001 | 2.32 |
| 10 | United Kingdom | 143 | 69,487,000 | 2.06 |

Israel is 15th in this ranking (1.36). The first three have only 1–3 laureates each, so their position is sensitive to a single prize.
