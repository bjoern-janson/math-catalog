# What can memory costs reveal about hidden tasks?

[Open problem 1](../OPEN_PROBLEMS.md) · [Implementation](overlap.py) · [Finite checks](../test_repair.py)

Two tasks can share a bit without the overall memory cost revealing it. Restricting which tasks may be requested makes that bit visible. For independent binary coordinates, these restricted measurements identify every overlap up to renaming coordinates. In the worst case every nonempty restriction matters.

These are mathematical arguments and executable checks outside the source catalog. No priority or Lean verification is claimed.

## Measurement model

Fix today's answer U. All combinations of n raw bits remain possible. If U takes several values independently of the bits and must be retained, multiply all memory state counts by the number of possible U values. The code must distinguish those values and the same construction can be used for each.

Task i returns the bits in a set A_i of coordinates. Task labels are fixed. Empty and duplicate tasks are allowed. A deterministic encoder sees all bits before the requested task is revealed. A decoder sees the code and task label, then reads up to b individual raw bits adaptively at unit cost. Require exact answers on every input. Charge fixed-width memory and worst-case probes separately. Computation and the description of the decoder are free.

For a declared subfamily S, let M_b(S) be the minimum number of code values needed to answer **any one** task in S. Reoptimize the code for each S. These are measurements of optimal costs. One deployed encoder's observed usage need not equal them.

A cell is a set of inputs sharing one code value. Call it feasible if each allowed task has a depth-b decision tree correct on that cell. Feasibility is inherited by subsets. Form a hypergraph on inputs with the minimal infeasible cells as edges. Then M_b(S) is its chromatic number. Every encoder gives a coloring with no monochromatic edge. Conversely each color class admits a tree for each task, so the color and task select a decoder. This argument requires that the decoder may choose the tree by color. It parallels [Matrix P4b](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md#L847-L861) under the explicit assumptions above.

## 1. Optimal retention for disjoint fields

Let K be all k labels and suppose their fields are disjoint, with lengths m_i. Ignore unused bits. Then

$$
L(b)=\log_2 M_b(K)=\sum_i \max(m_i-b,0).
$$

**Lower bound.** Within one cell each field has at most 2^b possible outputs by the leaf bound and at most 2^{m_i} by its length. Since the tuple of fields identifies the input, cell size is at most the product of those minima. Divide the total input count by that product. This bound allows nonlinear storage and adaptive reads.

**Attainment.** Keep max(m_i − b, 0) arbitrary coordinates of each field. Read the rest of the requested field. With s spare bits, choose the smallest nonnegative integer b satisfying L(b) ≤ s. For two eight-bit fields and eight spare bits this keeps four from each. Keeping only U or spending all eight bits on the more frequent field both require eight probes in the worst case, assuming both requests remain possible. All three policies face the same storage cap. This extends the coordinate-retention example in [OpenCore R016](https://github.com/bjoern-janson/opencore/blob/d85aac9fa35ea4ba21afebc73b9cb8970c2a1dbf/crank/C4_EQUAL_SUFFICIENCY_UNEQUAL_REPAIRABILITY.md#L258-L300).

**Inverse.** Each field contributes one to L(b) − L(b+1) exactly when its length exceeds b. Hence L(j−1) − 2L(j) + L(j+1) counts fields of length j for every positive j. This recovers the multiset of positive lengths. It cannot attach labels to them.

## 2. A collision and its simplest resolution

For tasks (ab, bc) and (ab, c), the complete curves M_b(K) are both 8, 2, 1 for b = 0, 1, 2 and stay at 1. All three bits are required at zero probes. At one probe keep the shared b in the first system or a in the second. A two-bit task rules out a single code value. At two probes read the requested bits directly.

Allow only task 2 at zero probes. The first system needs four code values and the second needs two. One measurement distinguishes this pair. It also exposes a weakness of the example, since the second tasks differ in size.

## 3. Recovering arbitrary overlaps

Measure r(S) = log₂ M₀(S). Two inputs differing on a requested coordinate must have distinct codes, and storing the union suffices. Thus r(S) is the union size. The empty measurement is always zero.

For every nonempty T within K, let c(T) count coordinates used by exactly the tasks in T. Coordinates used nowhere are invisible. Compute

$$
g(B)=r(K)-r(K\setminus B)=\sum_{\varnothing\ne T\subseteq B}c(T).
$$

Indeed, deleting B removes precisely those coordinates whose entire support lies in B. Subtract the counts of proper subsets in increasing order of size, or use Boolean lattice Möbius inversion,

$$
c(T)=\sum_{B\subseteq T}(-1)^{|T|-|B|}g(B).
$$

Each support strictly inside T cancels by pairing terms with and without a spare label. T itself survives once. Matching coordinates within each equal support produces a renaming, proving completeness. Conversely any nonnegative integer counts give a realization by creating that many fresh bits of each support. This also supplies a consistency check for measurements. The implementation uses O(k 2^k) arithmetic operations and O(2^k) space.

## 4. Even equal task sizes and pairwise overlaps can hide a difference

| Task | Triangle | Shared center |
|---|---|---|
| 1 | bc | ad |
| 2 | ac | ac |
| 3 | ab | ab |
| 4 | abcd | abcd |

In both worlds each of the first three tasks has size two and every pair among them shares one bit. Task 4 forces the same global curve of 16, 8, 4, 2, 1 memory states at budgets zero through four. Yet the first three tasks together require three bits of memory in the triangle and four in the shared center at zero probes. The other 14 nonempty subfamilies agree at every budget.

## 5. Sharp measurement bound

For k labelled tasks with unrestricted numbers of independent bits, **all 2^k − 1 nonempty zero-probe measurements are necessary in the worst case**, even with adaptive selection of which subfamily to measure. This counts queries returning one exact r(S), with no given union size or other side information.

**Witness for each missing measurement.** Fix nonempty D. For every subset E of D make a bit with support (K ∖ D) ∪ E. Put even-sized E in one world and odd-sized E in the other. Ignore unused bits. A request family meeting K ∖ D sees all bits in both worlds. For a strict subset S of D, toggle a label in D ∖ S to pair even and odd supports with identical restrictions to S. At D alone, the empty E is invisible and the counts differ by one. In fact every other subfamily agrees at every probe budget. Outside D a universal task determines the curve, and inside a strict subset the restricted systems are isomorphic. Unused bits cannot improve an optimum since they may be fixed to constants.

**Adaptive lower bound for zero-probe queries.** Start with one bit of each nonempty support. For any omitted D, subtract the even witness counts and add the odd ones. Every support occurs at most once in the subtracted witness, so the result stays nonnegative. Every answer seen on the original path is unchanged, yet r(D) changes. An exact procedure must therefore query every D on that path. This argument concerns zero-probe queries only. It does not give the same adaptive bound for richer queries.

**A cheaper regime.** If each bit occurs in at most d tasks, measure only subfamilies of sizes one through d. By inclusion-exclusion the intersection size for T is the sum of r(S) over nonempty subsets S of T with sign positive for odd sizes and negative for even sizes. Each intersection counts supports containing T. Subtract strict supersets in descending order, starting at d. For d = 2, singleton and pair measurements suffice. The triangle example shows why an unrestricted pairwise rule fails.

## Reproduction

Run `python3 -m unittest -v test_repair` at the repository root with Python 3.10 or later. No dependencies or network are needed.

- Enumerate every nonempty input cell for each partition of one through four coordinates. Compute the best adaptive decision depth by trying every next probe. Check maximum cell size and an attaining encoder in 103 family/budget cases.
- Enumerate all 4,140 partitions of eight inputs for each of the two three-bit examples.
- Compare inversion with direct membership counts for all 69,904 ordered lists of one through four tasks on four bits, including repeats and empty tasks.
- Check the pair shortcut on all 1,331 four-task systems on three bits with at most two tasks per bit.
- Check every omitted subfamily through eight labels (502 witnesses) and reject malformed profiles.

The unresolved question is how much of this survives when bits are correlated or tasks compute general functions. At zero probes the count is then the number of distinct joint outputs, which need not encode coordinate overlaps.
