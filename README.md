# Math Catalog

Liquid Wood Labs · 27 December 2026

**How does changing a system change what it can do next?** Two systems can give the same answer today and face very different costs when the question changes.

## A ten-minute tour

1. [Read the synthesis](SYNTHESIS.md) for a worked example, experimental results and claims that failed.
2. [Compare the concepts](CONCEPTS.md) to see what each project means by sufficiency, reach and repair.
3. [Trace the dependencies](DEPENDENCIES.md) to distinguish deductions from analogies.
4. [Explore the open problems](OPEN_PROBLEMS.md) for questions and tests that could settle them.

The guides interpret selected sources. The original statements, formulas and candidate passages remain separate collections.

## Source statements

[Browse the 72 statements](catalog/README.md) · [Read the JSON](catalog/results.json) · [Run the battery example](battery/README.md)

This catalog collects mathematical statements from seven research repositories. Each entry has a stable ID, an excerpt and a link to the exact lines in the source commit.

| Theorems | Corollaries | Propositions | Lemmas |
|---:|---:|---:|---:|
| 35 | 22 | 9 | 6 |

## Formula collection

[Browse 89 standalone formulas](formulas/README.md) · [JSON with LaTeX](formulas/entries.json)

The F series collects definitions, scores, models, conditions, conjectures and algorithms in neutral notation. These entries are separate from the 72 source statements. Their labels describe how to read them, without claiming originality or proof.

## Explore beyond the catalog

[Inventory index](inventory/index.json) · [Search script](inventory/find.py)

Search 15,463 candidate passages across 75 public repositories (76 snapshots, including a historical Hexcore snapshot) by repository, tag or file path. They include definitions, formulas, possible counterexamples, conjectures, derivations, implementations and measurements. The original 72 entries are unchanged. The wider search includes unreviewed and repeated passages.

Run `python3 inventory/find.py --tag definition --repo opencore` to print the matching source links.

## Find a statement

Open the [index](catalog/README.md) and search for an ID, title or repository. For example, [R005](catalog/README.md#opencore) asks when two states have the same consequences. Its source link gives the definition and assumptions.

For software, start with [catalog/results.json](catalog/results.json). Look up entries by `id`. Keep that ID when correcting a title or refreshing a source. The fields `repo`, `commit`, `path`, `start` and `end` locate the original passage.

The labels come from the source authors. No entry has a Lean proof in this repository. The catalog makes no claim of novelty.

## Reproduce the checks

Run `python3 -m unittest -v` from the repository root with Python 3.10 or later. The tests check the local index, source references and battery implementation. They work offline and do not assess the mathematical arguments.

The [battery experiment](battery/README.md) is a separate worked example of finite automata. Its [proofs](battery/MATHEMATICS.md) and [measurements](battery/results.json) are outside the 72-entry count. The original `math2.py` and `experiment.py` commands still work from the root.
