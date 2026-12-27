# What survives a change of task?

[Catalog](README.md) · [Concepts](CONCEPTS.md) · [Dependencies](DEPENDENCIES.md) · [Open problems](OPEN_PROBLEMS.md)

Imagine two devices that both report whether a battery is full. One remembers the charge level. The other remembers the light and the paint color. Both answer perfectly. Give each device one more question. **Will the light come on after one press of the charge button?**

An empty battery and a half-full battery of the same color look identical to the second device. Only one will light up. Once the device has discarded that distinction, no clever reading of its stored data can recover it.

The [battery experiment](battery/README.md) makes this precise. With the light as output, 12 physical states reduce to three distinguishable states and all button sequences reduce to eight effects. Expose the full state and the same machine has 12 distinguishable states and 32 effects. The observer determines which differences count.

## What if both devices have the same memory?

In OpenCore’s [R015](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C4_EQUAL_SUFFICIENCY_UNEQUAL_REPAIRABILITY.md#L105-L140) and [R016](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C4_EQUAL_SUFFICIENCY_UNEQUAL_REPAIRABILITY.md#L258-L300), the current question asks for a bit U. One representation keeps U and an m-bit field V. Another keeps U and an m-bit field W. Under uniform inputs both retain m + 1 bits of entropy and both answer the question exactly.

Now ask for V. Under the source’s repair rules the first representation costs zero to repair and the second costs m. The gap grows with m. If the next question had asked for W, the reason to prefer V would disappear. The example establishes a separation. Choosing what to retain still requires assumptions about future tasks or a policy for handling uncertainty.

## What changes when the system acts?

[Revisics](https://github.com/bjoern-janson/revisics/blob/f5874063b06997f49f3ee80d291de879c8d27a7f/README.md) asks how transformations alter the transformations available afterward. Three projects give that question different operational meanings.

| Question | Reported finding | Limit |
|---|---|---|
| Can practice be valuable even when it teaches the planner nothing? | In [Voyager 2, S01.1](https://github.com/bjoern-janson/voyager2/blob/b3b0999b20da3a4d6a182af1296a8baf1fe820c6/BRIEF.md), practicing B2 gives the lowest immediate return and no information about the transfer rule, yet maximizes expected total output by preparing components for later jobs. | The ranking changes with the transfer assumptions. This is a solved toy model. |
| When should a system search for a new representation? | [Negative-Space Search v0.7](https://github.com/bjoern-janson/negative-space-search/blob/307c24576ebea951be04d187c61e7428f4f0e184/README.md) kept invention quality and held-out transfer level with an always-expanding baseline while cutting candidate evaluations from 7,800 to 5,200. | The evidence supports cheaper search in this benchmark. The stronger claim of superior invention did not survive comparison. |
| Can a later step restore a missing distinction? | In [Adaptive Leverage V2-0](https://github.com/bjoern-janson/adaptive-leverage/blob/2d68c20301a7765a8a6e17b37f9c40bb878db29b/scientific_runs/ALCF-V2-0-001/SCIENTIFIC_RESULT.md), with a live correction route and no refinement, the mismatched arm lost all four tested correction opportunities. With refinement and a live route, both arms retained all four. | Mismatch alone did not determine failure. Blocking the route defeated both arms. |

A higher score alone cannot tell us which mechanism changed. [Reach](https://github.com/bjoern-janson/reach/blob/92b42dec33e3fd62214ffd5551130a670eb4b923/paper/manuscript.md) gives the unchanged generator the same evidence and asks whether it could already construct the target within budget. Exhaustive checks in designed finite families make that question answerable. Generalizing the test to larger systems remains difficult.

## Where the synthesis stops

[Corrigibility Distillation](https://github.com/bjoern-janson/corrigibility-distillation/blob/9e264a91a0ed15d60cb498a8d29e1e0abea09be9/README.md) examined 14 repositories. Its summary reports three local necessities supported, five undemonstrated and one disconfirmed. It found no common mechanism across the corpus. A proposed combination of Negative-Space Search and Future Sufficiency stopped before execution because the inputs and outputs did not line up. That left the hypothesis untested.

The useful common question is **which future action becomes possible, cheaper or impossible after this change?** An answer needs a target, allowed operations, costs and a deadline. The [dependency map](DEPENDENCIES.md) shows where those assumptions already support deductions. The [open problems](OPEN_PROBLEMS.md) ask how far the deductions travel.

This is an editorial reading of selected pinned sources. The examples report source claims without an independent proof audit, replication or priority review.
