# Math Catalog

Liquid Wood Labs · 27 December 2026

**How does changing a system change what it can do next?** Two systems can give the same answer today and face very different costs when the question changes.

## A ten-minute tour

1. [Read the synthesis](SYNTHESIS.md) for a worked example, experimental results and claims that failed.
2. [Compare the concepts](CONCEPTS.md) to see what each project means by sufficiency, reach and repair.
3. [Trace the dependencies](DEPENDENCIES.md) to distinguish deductions from analogies.
4. [Explore the open problems](OPEN_PROBLEMS.md) for questions and tests that could settle them.
5. [Recover hidden task overlaps](repair/README.md) from memory costs and run `python3 -m unittest -v test_repair` for the finite checks.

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

[Inspect formula provenance](formulas/PROVENANCE.md) · [Reference data](formulas/provenance.json)

Every F entry links to its published catalog version. Seven have a matching mathematical form in a public comparison, 18 have partial support only and 64 have no recorded comparison. These links do not establish which passage inspired a formula.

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

## Source verification

Run `python3 audit_sources.py` from the repository root with internet access. This optional check reads each pinned public file once from GitHub. It compares all R excerpts with their declared lines, checks each F record against its published JSON and verifies the recorded comparison passages by SHA-256. Line numbers start at one and include both endpoints. The digest covers UTF-8 text joined with LF, without a trailing line separator. Spaces are significant.

To use files retrieved separately, run `python3 audit_sources.py --mirror DIRECTORY` with files arranged as `DIRECTORY/repo/commit/path`. Missing files and mismatches are reported separately. Either gives a nonzero exit status. The audit checks text fidelity only. Formula interpretation, attribution and proof validity require human review.

When adding a formula, pin its published JSON object in [the reference data](formulas/provenance.json) and update [the reading view](formulas/PROVENANCE.md). Record only public comparisons you can explain. Leave comparisons empty when uncertain.
