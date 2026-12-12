# Token cost: direct read vs. knowledge graph

## Inputs

| Source | Tokens |
|---|---|
| Step 9 · direct read of both Excel files (measure.md) | 8,600 per question |
| Step 10 · graph queries on both graphs (measure.md) | 15,700 per question |
| Build kg-a (cost.json) | 65,850 |
| Build kg-b (cost.json) | 65,182 |
| **Build both graphs** | **131,032** (one-time) |

Precision: `/context` rounds to 0.1k, so each per-question cost is accurate to about ±100 tokens, from one run each. The build figures are the extraction subagent's total tokens (cost.json lists them all as input) and leave out what the main session spent running graphify, so the real build cost is higher.

## Comparison

| method | cost per question | answer (full / partial) |
|---|---|---|
| Direct reads of both Excel files | 8,600 | full (correct top-5: Faroe Islands, Saint Lucia, Iceland, Sweden, Switzerland) |
| Build both graphs + graph queries | 15,700 (+131,032 one-time build) | none (not even partial: the graphs have no per-country numbers) |

## Break-even

For n questions:

- Direct: 8,600 × n
- Graph: 131,032 + 15,700 × n

The graph is cheaper only if 131,032 + 15,700n < 8,600n, which means 7,100n < −131,032. No positive n satisfies this, so **there is no break-even**. Each graph question costs 7,100 tokens more than a direct read, so the gap grows with every question. After 10 questions the graph path costs 288,032 tokens and the direct path costs 86,000.

Even if a graph query cost 0 tokens, the build alone would need 131,032 / 8,600 ≈ 15.2 questions, so at least 16 questions, to pay for itself. That holds only if the graph can actually answer the questions, and here it could not.

## When would I build a graph?

I would build a graph when the source is large and spread over many files, so a direct read is expensive and the build cost is shared across many questions. It pays off for questions about structure and relationships (what connects to what, where data comes from, how code calls code), not for exact numeric lookups that a table already answers. For small spreadsheets and questions that need the actual values, reading the file directly is cheaper and more accurate.
