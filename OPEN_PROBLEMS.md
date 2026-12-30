# Open problems

[Catalog](README.md) · [Synthesis](SYNTHESIS.md) · [Concepts](CONCEPTS.md) · [Dependencies](DEPENDENCIES.md)

These questions are open in the work reviewed here. Each proposed test focuses on one claim. Follow-up results are linked separately. No priority is claimed.

## 1. Which distinctions should a system keep?

[R016](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C4_EQUAL_SUFFICIENCY_UNEQUAL_REPAIRABILITY.md#L258-L300) shows that equal present performance and memory can hide an arbitrarily large repair gap. The next question is how to choose between representations **before** the next target is revealed.

**Smallest useful test.** Fix a finite family of possible next targets, a storage limit and a cost for each allowed query. Among representations sufficient today, minimize the worst repair cost over that family. Enumerate small cases exactly. Compare against keeping the most frequently requested features and against a policy that stores only the current answer and buys missing information later. Charge all policies for storage and queries on the same terms.

**What would settle it?** A decision rule with a proved bound for a declared target family, or a pair of indistinguishable histories requiring opposite retention decisions. A tie across symmetric targets would give no reason to favor either field in the [worked example](SYNTHESIS.md).

**Partial resolution.** [Optimal retention and overlap reconstruction](repair/README.md) gives the exact minimax rule for disjoint independent binary fields at unit probe cost. For overlapping coordinate tasks it recovers the incidence structure from restricted zero-probe costs. The general cost model remains open.

## 2. Did the generator gain a capability?

[Negative-Space Search](https://github.com/bjoern-janson/negative-space-search/blob/307c24576ebea951be04d187c61e7428f4f0e184/README.md) saved evaluations. [Reach](https://github.com/bjoern-janson/reach/blob/92b42dec33e3fd62214ffd5551130a670eb4b923/paper/manuscript.md) offers a way to ask whether a generator gained access to a previously unavailable construction.

**Test.** Freeze the task, language of constructions, meaning of equivalent outputs and total resource budget. Give the old and updated generators identical evidence. In a finite case enumerate every distinct output the old generator can produce within budget. Check a proposed new output against that set and validate it on held-out tasks. Include the cost of the update.

**What would change the conclusion?** If the old generator can produce the same output, the example may demonstrate faster discovery. It cannot witness expansion of the bounded set. If enumeration is incomplete, absence remains unresolved.

## 3. When does practice beat information?

[Voyager 2](https://github.com/bjoern-janson/voyager2/blob/b3b0999b20da3a4d6a182af1296a8baf1fe820c6/BRIEF.md) gives an explicit starting point. With three deployment jobs per pair and symmetric operator and tool odds, B2 wins outright in the one-slot model when t(1 − q) > 0.75. Here t measures indirect transfer and q is the probability that practice helps only the exact pair.

**Test.** Allow the transfer rule to change between groups with a known probability. Solve the finite decision tree as that probability varies. Compare the best policy that uses observed outcomes with the best policy that ignores them but receives the same practice opportunities.

**What would settle it?** Identify where using outcomes strictly improves expected return, including ties and reversals. A choice that merely looks exploratory supplies no evidence that the information it provides has value.

## 4. Can improvement compound while correction remains possible?

[F036–F037](formulas/README.md#reachability-and-rates) propose links between generator changes, expansion and capability gains. [Adaptive Leverage](https://github.com/bjoern-janson/adaptive-leverage/blob/2d68c20301a7765a8a6e17b37f9c40bb878db29b/scientific_runs/ALCF-V2-0-001/SCIENTIFIC_RESULT.md) shows why the correction routes available after each change also matter.

**Test.** Give an adaptive system and a fixed learning procedure identical sequences of unfamiliar task families. Match total compute, memory, observations and validation costs. Measure the cost to reach a fixed held-out accuracy on each new family. At each stage introduce a controlled error and measure recovery by a fixed deadline. Repeat with the learned update rule reset while retaining task knowledge.

**What would count against compounding?** A one-time advantage followed by parallel learning curves, an advantage that survives resetting the update rule unchanged, or a gain explained by uncharged memory. Report any loss of recovery separately. A falling learning cost alone cannot establish both parts of the claim.

Start with problem 1 for a finite mathematical question, or problem 2 for a direct check on a claimed discovery. Problem 4 needs both careful attribution and a meaningful correction test.
