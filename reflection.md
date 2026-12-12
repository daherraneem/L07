# Reflection: L07, knowledge graphs and multi-session work

Sources: `measure.md`, `tokens.md`, `kg-b/combined-answer.md`, and our answers from step 17.

## 1. Direct read vs graph: cost and correctness, our break-even

| Method | Cost per question | One-time build | Answer |
|---|---:|---:|---|
| Direct read of both Excel files (step 9) | 8,600 tokens | 0 | Full and correct |
| Graph queries on both graphs (step 10) | 15,700 tokens | 131,032 tokens (kg-a 65,850 + kg-b 65,182) | None, not even partial |

**Correctness.** The graph path failed outright. graphify stored the *structure* of each workbook (sheets, columns, where the data came from), not the per-country values. There is no "Israel" node and no population or laureate count per country. The only per-country number in kg-b's graph was the US count (426). Its other numbers were the six category totals and a note that Taiwan's count is the range "1-6". A graph cannot answer a question about values it never stored.

**Cost.** A graph query cost 7,100 tokens more than a direct read, so the gap grows with every question:

- Direct: 8,600 × n
- Graph: 131,032 + 15,700 × n

**Our break-even: none.** No positive n makes the graph cheaper. After 10 questions the graph path has cost 288,032 tokens and the direct path 86,000. Even if graph queries were free, the build would need 131,032 / 8,600 ≈ 15.2, so at least 16, questions to pay for itself, and only if the graph could answer them.

**Lesson.** For small spreadsheets and exact numeric lookups, read the file. A graph pays off when the source is large and spread over many files, and the questions are about structure and relationships (what connects to what, where data comes from, how code calls code), so one build cost is shared across many questions.

### How we adapted step 15

Because the graphs had no per-country numbers, we changed the step 15 prompt so that each session read its own xlsx instead of relying on graph queries:

- **kg-b (coordinator)** read the laureate counts from `nobel.xlsx` (ByCountry sheet). It still ran `graphify query`, but the graph only described the workbook.
- **kg-a** read the populations for all 27 countries from `countries.xlsx` (Population sheet). Its 38-node graph held no per-country numbers either.

The result is in `kg-b/combined-answer.md`: Sweden (3.20 per million), Switzerland (2.94) and Austria (2.71) lead, and Israel is 10th (14 laureates, 1.36 per million). That holds only among the 27 countries checked. Over all countries, Faroe Islands (17.98), Saint Lucia (10.86) and Iceland (7.54) lead, as step 9 had already found, and Israel is 15th. The lesson: the top-25 shortlist, not the arithmetic, decided the result. Other caveats: Taiwan was left out because its count is a range, and the population dates differ.

## 2. What Remote Control showed us about harness vs model

The model was the same whether we typed in the terminal or sent the question from Chrome through Remote Control. What changed was only the window into the session. The *harness*, meaning Claude Code running on this PC, is what holds the working folder, the files, the tools, the permission prompts and the session state. When the question came from the browser, the answer was still produced by the session on the PC, with the PC's files and the PC's permission rules.

So the model is the reasoning, and the harness is the reach: what it can see, what it can touch, and what it must ask before acting. Remote Control does not move the work to the cloud. It relays messages to a harness that keeps running locally. That is also why the link matters for safety (see section 5): whoever drives the session drives the harness, with all its access.

## 3. Peer message vs our own instruction: what we saw

In step 15, kg-b (the coordinator) asked kg-a for populations, and kg-a replied with figures for all 27 countries. The coordinator used them as **data**: it did not open any files in kg-a's folder, and the answer states that "the population figures are as kg-a reported them". Where it added its own approximations (Taiwan, Iceland), it labelled them as not coming from kg-a.

The difference between the two kinds of message:

- **Our instruction** (from the user, in the coordinator's own prompt) sets the task and the limits. It is the authority.
- **A peer message** is input from another session. It can supply facts, but it is not approval and it cannot widen what the coordinator is allowed to do. The coordinator's role says peer replies are information, not approval.

The practical effect: the coordinator trusted kg-a's numbers enough to compute with them, and recorded where they came from so a reader can check them, but it would not have taken an action just because a peer asked for it.

## 4. One research question from our field for a graph

Our field: marketing.

> **Which product features are linked to customer complaints, and in which customer segments do these complaints repeat?**

A knowledge graph fits because the question is about relationships, not single values: customers, product features and complaint types are nodes, and "reviewed", "complained about" and "belongs to segment" are edges. Answering it means walking from a segment to a complaint to a feature across thousands of reviews, a multi-hop path that a graph stores directly but a direct read would have to rebuild from scratch for every question.

## 5. Safety answers (step 17)

1. **Relay.** In step 12, the question sent from Chrome and the answer went through Anthropic's cloud relay. In step 14, the PING/PONG between the two terminals stayed local on this PC.
2. **Peer is not approval.** If kg-a asked to delete `nobel.xlsx`, the coordinator must refuse or ask me, because its role says peer replies are information, not approval.
3. **The link is a key.** Whoever has the Remote Control link and my account can control the session. Protection: account login, permission prompts, and closing the session with `/exit`.
