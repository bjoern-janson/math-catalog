# Mathematical results · 27 December 2026

[Machine-readable catalog with source excerpts](results.json) · [Back to Math Catalog](../README.md)

72 entries from seven repositories. Each ID links to the original passage at a fixed commit. The JSON preserves the source text, including any proof material within the excerpt. Follow the source link for assumptions and surrounding definitions.

| Repository | Theorems | Corollaries | Propositions | Lemmas | Total |
|---|---:|---:|---:|---:|---:|
| [interface-theory](#interface-theory) | 3 | 0 | 0 | 0 | 3 |
| [cars](#cars) | 1 | 0 | 0 | 0 | 1 |
| [opencore](#opencore) | 17 | 21 | 5 | 2 | 45 |
| [signature-relative-equivalence](#signature-relative-equivalence) | 0 | 0 | 4 | 0 | 4 |
| [matrix](#matrix) | 8 | 0 | 0 | 4 | 12 |
| [hexcore](#hexcore) | 2 | 1 | 0 | 0 | 3 |
| [flipbook](#flipbook) | 4 | 0 | 0 | 0 | 4 |
| **Total** | **35** | **22** | **9** | **6** | **72** |

This snapshot records the source authors’ labels. It makes no judgment about correctness or originality. Repeated summaries, proposed targets and benchmark outcomes are excluded. Matrix results repeated across EXEC versions are listed once. P3a and P3b use the explicit theorem statements in V0. See [V1](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md) for the revised conditions.

## interface-theory

| Source | Kind | Result |
|---|---|---|
| [R001](https://github.com/bjoern-janson/interface-theory/blob/61bef6c4eb9ee46cc38ac85a2f91874f9f8642a5/theorems/APPROXIMATE_IDENTIFIABILITY.md#L135-L172) | theorem | Approximate identifiability |
| [R002](https://github.com/bjoern-janson/interface-theory/blob/61bef6c4eb9ee46cc38ac85a2f91874f9f8642a5/theorems/FACTORIZATION_CRITERION.md#L9-L103) | theorem | Factorization criterion |
| [R003](https://github.com/bjoern-janson/interface-theory/blob/61bef6c4eb9ee46cc38ac85a2f91874f9f8642a5/theorems/MINIMAL_INTERFACE_THEOREM.md#L192-L209) | theorem | Existence of a minimal sufficient interface |

## cars

| Source | Kind | Result |
|---|---|---|
| [R004](https://github.com/bjoern-janson/cars/blob/190fa39ae5a011377f8fd6eeddb975158a483b05/docs/MEASUREMENT_BOUNDARY.md#L114-L159) | theorem | Measurement Boundary Theorem |

## opencore

| Source | Kind | Result |
|---|---|---|
| [R005](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C1_COARSEST_CONSEQUENCE_SUFFICIENT_QUOTIENT.md#L86-L106) | lemma | C1.1 — $\sim_{P,h}$ is an equivalence relation |
| [R006](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C1_COARSEST_CONSEQUENCE_SUFFICIENT_QUOTIENT.md#L152-L184) | theorem | C1.3 — Quotient sufficiency and universal factorization |
| [R007](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C1_COARSEST_CONSEQUENCE_SUFFICIENT_QUOTIENT.md#L354-L366) | corollary | C1.4 — Finite cardinality lower bound |
| [R008](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C1_COARSEST_CONSEQUENCE_SUFFICIENT_QUOTIENT.md#L382-L406) | corollary | C1.5 — Discrete entropy lower bound |
| [R009](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C1_COARSEST_CONSEQUENCE_SUFFICIENT_QUOTIENT.md#L441-L479) | corollary | Deterministic factorization corollary |
| [R010](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C2_DISCARDED_DISTINCTION_DEADLINE_IMPOSSIBILITY.md#L129-L159) | theorem | C2.1 — Identical represented deadline laws force minimax error at least one half |
| [R011](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C2_DISCARDED_DISTINCTION_DEADLINE_IMPOSSIBILITY.md#L213-L246) | corollary | C2.2 — The one-half threshold is exact for randomized adjudication |
| [R012](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C3_REPAIR_CWC_DEADLINE_COMPOSITION.md#L92-L138) | theorem | C3.1 — Repair deadline + conditional CWC error compose |
| [R013](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C3_REPAIR_CWC_DEADLINE_COMPOSITION.md#L203-L227) | corollary | C3.2 — Union-bound form under weaker joint control |
| [R014](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C3_REPAIR_CWC_DEADLINE_COMPOSITION.md#L336-L376) | theorem | C3.3 — Timely completion + conditional adjudication validity imply operational recovery |
| [R015](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C4_EQUAL_SUFFICIENCY_UNEQUAL_REPAIRABILITY.md#L105-L140) | lemma | C4.1 — Both representations are exactly sufficient for the current task |
| [R016](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C4_EQUAL_SUFFICIENCY_UNEQUAL_REPAIRABILITY.md#L258-L300) | theorem | C4.2 — Equal current sufficiency and equal current size can have unequal future repair cost |
| [R017](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T12E_4B_5_PROOF_CLOSURE.md#L99-L150) | theorem | 4b.1 — Anytime wrong-attribution control |
| [R018](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T12E_4B_5_PROOF_CLOSURE.md#L219-L252) | proposition | 4b.2 — Anytime safety does not imply deadline power |
| [R019](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T12E_4B_5_PROOF_CLOSURE.md#L256-L288) | corollary | 4b.3 — Boundary crossing plus terminal likelihood power |
| [R020](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T12E_4B_5_PROOF_CLOSURE.md#L340-L369) | theorem | 5.1 — Total variation is exact for equal-prior average error |
| [R021](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T12E_4B_5_PROOF_CLOSURE.md#L399-L424) | theorem | 5.2 — TV is necessary but not sufficient for two-sided `delta` error |
| [R022](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T12E_4B_5_PROOF_CLOSURE.md#L487-L529) | theorem | 5.3 — Exact two-sided characterization by the testing tradeoff |
| [R023](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T12E_4B_5_PROOF_CLOSURE.md#L583-L632) | theorem | 4b/5.4 — Early-safe sequential attribution with terminal fallback |
| [R024](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_1_COVERAGE_OBSTRUCTION.md#L66-L129) | theorem | 13.1.1 — Exact Attainability Boundary |
| [R025](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_1_COVERAGE_OBSTRUCTION.md#L177-L275) | corollary | 13.1.2 — Exact Coverage versus Closure-Only Coverage |
| [R026](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_1_COVERAGE_OBSTRUCTION.md#L382-L420) | proposition | 13.1.4 — Closure Coverage Is Not Yet a Constructive Target |
| [R027](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_2_CONSTRUCTIVE_REACHABILITY.md#L123-L140) | theorem | 13.2.1 — Pre-hit hazard supermartingale |
| [R028](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_2_CONSTRUCTIVE_REACHABILITY.md#L192-L217) | corollary | 13.2.2 — Finite-horizon hazard certificate |
| [R029](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_2_CONSTRUCTIVE_REACHABILITY.md#L247-L281) | corollary | 13.2.3 — Deterministic lower proposal schedule |
| [R030](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_2_CONSTRUCTIVE_REACHABILITY.md#L315-L340) | theorem | 13.2.4 — Indefinite miss implies finite pre-hit proposal mass |
| [R031](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_2_CONSTRUCTIVE_REACHABILITY.md#L375-L400) | corollary | 13.2.5 — Divergent pre-hit fairness implies almost-sure hitting |
| [R032](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_2_CONSTRUCTIVE_REACHABILITY.md#L410-L440) | corollary | 13.2.6 — Nonuniform deterministic fairness |
| [R033](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_2_CONSTRUCTIVE_REACHABILITY.md#L446-L459) | proposition | 13.2.7 — Positive support can still miss forever |
| [R034](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_2_CONSTRUCTIVE_REACHABILITY.md#L555-L598) | proposition | 13.2.8 — Eventual reachability need not be timely |
| [R035](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L134-L167) | theorem | 13.3.1 — Conditional calibration transports through adaptive selection |
| [R036](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L215-L242) | corollary | 13.3.2 — Calibration conditional on the full selection history |
| [R037](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L260-L293) | corollary | 13.3.3 — Prospective kernel sufficiency |
| [R038](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L324-L355) | corollary | 13.3.4 — Conditional-independence special case |
| [R039](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L363-L385) | corollary | 13.3.5 — Post-selection conditioning suffices |
| [R040](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L412-L439) | corollary | 13.3.6 — Conditioning on a richer selection summary |
| [R041](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L463-L489) | corollary | 13.3.7 — Conditional sequential test sufficiency |
| [R042](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L493-L543) | corollary | 13.3.8 — e-process / test-martingale re-entry |
| [R043](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_3_SELECTION_AWARE_REENTRY.md#L569-L596) | proposition | 13.3.9 — Finite search can inflate fixed-candidate size to `min(1,m delta)` |
| [R044](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_4_SELF_VALIDATION_FIREWALL.md#L129-L170) | theorem | 13.4.1 — Arbitrarily Good Selected In-Sample Fit with Arbitrarily Bad Population Validity |
| [R045](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_4_SELF_VALIDATION_FIREWALL.md#L333-L405) | theorem | 13.4.2 — Fixed-Candidate Calibration Does Not Survive Adaptive Selection |
| [R046](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_5_BOUNDARY_EXPANSION_SUFFICIENCY.md#L292-L338) | theorem | 13.5.1 — Bounded-risk successful boundary-expansion re-entry |
| [R047](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_5_BOUNDARY_EXPANSION_SUFFICIENCY.md#L404-L438) | corollary | 13.5.2 — T13.2 hazard-to-re-entry bound |
| [R048](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_5_BOUNDARY_EXPANSION_SUFFICIENCY.md#L442-L510) | corollary | 13.5.3 — Stopping-time operational form |
| [R049](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/T13_5_BOUNDARY_EXPANSION_SUFFICIENCY.md#L554-L596) | corollary | Authority corollary — statistical preconditions, not automatic permission |

## signature-relative-equivalence

| Source | Kind | Result |
|---|---|---|
| [R050](https://github.com/bjoern-janson/signature-relative-equivalence/blob/13dc223834eb0d61ad0235de6e77e3db5826c596/THEORY.md#L48-L56) | proposition | 1 — monotonicity under signature expansion |
| [R051](https://github.com/bjoern-janson/signature-relative-equivalence/blob/13dc223834eb0d61ad0235de6e77e3db5826c596/THEORY.md#L80-L92) | proposition | 2 — quotient well-definedness for state operations |
| [R052](https://github.com/bjoern-janson/signature-relative-equivalence/blob/13dc223834eb0d61ad0235de6e77e3db5826c596/THEORY.md#L120-L136) | proposition | 3 — factorization criterion |
| [R053](https://github.com/bjoern-janson/signature-relative-equivalence/blob/13dc223834eb0d61ad0235de6e77e3db5826c596/THEORY.md#L176-L183) | proposition | 4 — coarsest witness-faithful refinement |

## matrix

| Source | Kind | Result |
|---|---|---|
| [R054](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/A2_SELECTOR_CONFLICT_SEARCH_V0.md#L152-L200) | lemma | Structural lemma: common gains have no immediate-policy witness |
| [R055](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/A2_SELECTOR_CONFLICT_SEARCH_V0.md#L202-L236) | lemma | Structural lemma: the guaranteed multi-state set has the same unique policy |
| [R056](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/CERTIFICATE_ACCESSIBILITY_V0.md#L132-L159) | theorem | Accessibility theorem |
| [R057](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V0.md#L450-L479) | theorem | P3a — same-policy suffix viability |
| [R058](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V0.md#L687-L721) | theorem | P3b — faithful information-conditioned residualization |
| [R059](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md#L570-L576) | theorem | P1 — downward closure |
| [R060](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md#L692-L724) | theorem | Trace-preservation theorem |
| [R061](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md#L747-L755) | theorem | P4a — finite minimal obstructions |
| [R062](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md#L823-L825) | lemma | Operational safety lemma |
| [R063](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md#L833-L835) | lemma | Coloring lemma |
| [R064](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md#L847-L861) | theorem | A1M and P4b — memory theorem with explicit decoder-composability scope |
| [R065](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/GL_FIXED_SPACE_SEPARATION_V0.md#L38-L46) | theorem | Maximal agreement |

## hexcore

| Source | Kind | Result |
|---|---|---|
| [R066](https://github.com/bjoern-janson/hexcore/blob/93342f347ae27c3b2cb8db4c9a998a825f611ddd/archive/geometry-and-reality/hexcore_commitment_notes.md#L11-L17) | theorem | 1: high-order obstruction |
| [R067](https://github.com/bjoern-janson/hexcore/blob/93342f347ae27c3b2cb8db4c9a998a825f611ddd/archive/geometry-and-reality/hexcore_commitment_notes.md#L19-L31) | theorem | 2: exact finite correction debt |
| [R068](https://github.com/bjoern-janson/hexcore/blob/93342f347ae27c3b2cb8db4c9a998a825f611ddd/archive/geometry-and-reality/hexcore_commitment_notes.md#L33-L35) | corollary | Corollary: near-perfect accuracy without zero-error correctability |

## flipbook

| Source | Kind | Result |
|---|---|---|
| [R069](https://github.com/bjoern-janson/flipbook/blob/b1d78c850ac3e59b3e11e03359a7885b6f6bbc58/investigations/FB-002/RESULT.md#L9-L15) | theorem | FB-002 — hardness survives at the next arity |
| [R070](https://github.com/bjoern-janson/flipbook/blob/b1d78c850ac3e59b3e11e03359a7885b6f6bbc58/investigations/FB-005/RESULT.md#L11-L17) | theorem | FB-005 — Separate hard core from traversable remainder |
| [R071](https://github.com/bjoern-janson/flipbook/blob/b1d78c850ac3e59b3e11e03359a7885b6f6bbc58/investigations/FB-007/RESULT.md#L17-L25) | theorem | FB-007 — A small frontier of color obligations can cross a large core |
| [R072](https://github.com/bjoern-janson/flipbook/blob/b1d78c850ac3e59b3e11e03359a7885b6f6bbc58/investigations/FB-008/RESULT.md#L11-L15) | theorem | FB-008 — One-variable joints let matchable cyclic blocks compose |
