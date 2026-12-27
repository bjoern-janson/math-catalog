# A vocabulary for comparing projects

[Catalog](README.md) · [Synthesis](SYNTHESIS.md) · [Dependencies](DEPENDENCIES.md) · [Open problems](OPEN_PROBLEMS.md)

Start with the sentence “these two states are the same.” Ask who observes them, what that observer may do, how long they can wait and which answer they need. Each choice changes the comparison.

## When different words mean the same thing

Let O be a deterministic observation and L the target. For a fixed domain, these are three ways to say the same thing.

- **Identifiability** — knowing O determines L.
- **Constancy on fibers** — whenever O(x) = O(y), then L(x) = L(y).
- **Factorization** — some decoder d on the observed values satisfies L = d ∘ O.

To build d, pick any state with the observed value and return its target. Constancy makes the choice irrelevant. Conversely, a decoder receiving identical inputs must give identical outputs. Compare Interface Theory [R002](https://github.com/bjoern-janson/interface-theory/blob/61bef6c4eb9ee46cc38ac85a2f91874f9f8642a5/theorems/FACTORIZATION_CRITERION.md#L9-L103) and the witness criterion [R052](https://github.com/bjoern-janson/signature-relative-equivalence/blob/13dc223834eb0d61ad0235de6e77e3db5826c596/THEORY.md#L120-L136). This argument says nothing about the cost of computing d.

## When similar words hide different questions

| Term | What to specify | Distinction that matters |
|---|---|---|
| Equivalence | Allowed operations and observable traces, [R050](https://github.com/bjoern-janson/signature-relative-equivalence/blob/13dc223834eb0d61ad0235de6e77e3db5826c596/THEORY.md#L48-L56) | Changing the available operations can split classes even if today's reading stays fixed. |
| Sufficiency | Target or consequence law and horizon, [R006](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C1_COARSEST_CONSEQUENCE_SUFFICIENT_QUOTIENT.md#L152-L184) | A sufficient representation may keep more information than the coarsest sufficient one. |
| Minimality | Available interfaces and their ordering, [R003](https://github.com/bjoern-janson/interface-theory/blob/61bef6c4eb9ee46cc38ac85a2f91874f9f8642a5/theorems/MINIMAL_INTERFACE_THEOREM.md#L192-L209) | A minimal member of a finite menu need not be unique. A canonical quotient may be unavailable in that menu. |
| Reachability | Actions, budget and success criterion, [Reach](https://github.com/bjoern-janson/reach/blob/92b42dec33e3fd62214ffd5551130a670eb4b923/paper/manuscript.md) | Reliable task performance and ability to construct a particular solution are separate measurements. |
| Repair | What can be queried again and at what cost, [R016](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C4_EQUAL_SUFFICIENCY_UNEQUAL_REPAIRABILITY.md#L258-L300) and [R067](https://github.com/bjoern-janson/hexcore/blob/93342f347ae27c3b2cb8db4c9a998a825f611ddd/archive/geometry-and-reality/hexcore_commitment_notes.md#L19-L31) | A missing bit may be recoverable at a price. The price depends on the permitted repair operations. |
| Correctability | Which errors must be fixed, by when and with what guarantee, [R068](https://github.com/bjoern-janson/hexcore/blob/93342f347ae27c3b2cb8db4c9a998a825f611ddd/archive/geometry-and-reality/hexcore_commitment_notes.md#L33-L35) | Small average error can coexist with a pair of cases that no allowed procedure always distinguishes. |
| Transformability | How the available operations change after acting, [Revisics](https://github.com/bjoern-janson/revisics/blob/f5874063b06997f49f3ee80d291de879c8d27a7f/README.md) | Two sets can have the same size while losing and gaining different actions. Compare [F020–F021](formulas/README.md#reachability-and-rates). |

## How to read contribution claims

Evidence and originality are separate judgments. A theorem label records how the source presents a statement. A new name or a separate repository supplies no evidence of priority.

| Description | Example or requirement |
|---|---|
| Established mathematics applied | The [battery example](battery/MATHEMATICS.md) applies Moore machine minimization and transformation monoids. |
| Independent rediscovery | Requires both an earlier result and evidence of an independent derivation. No such attribution is made here. |
| Potentially original formulation | The paired comparison in [Reach](https://github.com/bjoern-janson/reach/blob/92b42dec33e3fd62214ffd5551130a670eb4b923/paper/manuscript.md) is a candidate for comparison with prior methods. Priority remains unassessed. |
| Potentially original result | The specific finite cost formula in [R067](https://github.com/bjoern-janson/hexcore/blob/93342f347ae27c3b2cb8db4c9a998a825f611ddd/archive/geometry-and-reality/hexcore_commitment_notes.md#L19-L31) is a candidate for proof and literature review. Priority remains unassessed. |
| Unverified conjecture | [F036 and F037](formulas/README.md#reachability-and-rates) propose temporal and causal relationships that require separate tests. |

For any other entry, leave originality unassessed unless a comparison with earlier work supports a stronger judgment. The [inventory](inventory/index.json) indexes passages, including duplicates and implementation details. Its tags do not establish mathematical status.
