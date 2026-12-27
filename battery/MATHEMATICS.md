# Finite automata and transformation monoids

**Which button sequences can replace one another in every experiment?** This is an equality problem for functions. First decide which states an observer can tell apart. Then compare what the sequences do to those states.

## 1. The battery, by hand

Write empty, half full and full as 0, 1 and 2. A state is a pair $(b,r)$ of battery level and color, with four colors numbered 0 through 3. The JSON files store it as $3r+b$. The buttons act by

$$
\begin{aligned}
C(b,r)&=(\min(b+1,2),r),\\
D(b,r)&=(\max(b-1,0),r),\\
P(b,r)&=(b,(r+1)\bmod 4).
\end{aligned}
$$

Read words left to right. $CD$ means charge, then drain. The empty word $\varepsilon$ does nothing.

**Light only.** The lamp is on exactly when $b=2$. Color never changes the battery level, so two states with the same level always produce the same future readings. Full is immediately distinct. Charging once separates empty from half full. Hence the 12 states form exactly three observable classes.

Write a function as a triple listing its outputs from levels 0, 1 and 2, in that order. For example, $CD$ sends 0 to 0, 1 to 1 and 2 to 1. Reversing the order gives a different function.

| ID in [table.json](../examples/table.json) | Shortest word | Output triple |
|---:|:---:|:---:|
| 0 | $\varepsilon$ | (0, 1, 2) |
| 1 | C | (1, 2, 2) |
| 2 | D | (0, 0, 1) |
| 3 | CC | (2, 2, 2) |
| 4 | CD | (0, 1, 1) |
| 5 | DC | (1, 1, 2) |
| 6 | DD | (0, 0, 0) |
| 7 | CCD | (1, 1, 1) |

**Why exactly eight?** Imagine two batteries one level apart. Applying the same button to both can preserve the gap or close it. It can never reverse their order or widen the gap. This remains true after any number of presses.

Consequently, moving across any output triple, each of the two steps is either 0 or 1.

- Two flat steps allow three starting levels.
- One rise allows two starting levels and two positions for the rise, giving four triples.
- Two rises force the starting level to be 0, giving one triple.

That gives at most $3+4+1=8$. The table exhibits all eight. This proves the count for sequences of **any length**.

**Exact state.** Now every pair is visible immediately. Painting commutes with charging and draining. Every sequence therefore gives a battery function $f$ and a rotation by $j$ colors. Every combination occurs by taking a word from the table and appending zero to three paints. Distinct combinations differ on some input. If $M$ denotes the eight battery functions, the full transformation monoid is the direct product $M\times(\mathbb Z/4\mathbb Z)$, of size $8\cdot4=32$.

## 2. The general construction

A [world](../examples/battery.json) is a deterministic **Moore machine** with every state available as a starting point. Let $S$ be its finite state set, $A$ its button alphabet, $o:S\to Y$ its output function and $\delta_a:S\to S$ the transition for button $a$. The set $A^*$ contains all finite words. Define

$$
\delta_\varepsilon=\mathrm{id}_S,\qquad
\delta_{wa}=\delta_a\circ\delta_w.
$$

### State equivalence and minimization

Two states are equivalent if no future experiment can distinguish them.

$$
s\sim t \iff \forall w\in A^*,\quad o(\delta_w(s))=o(\delta_w(t)).
$$

This is an equivalence relation because it compares functions for equality. It respects each button, since testing a continuation after $a$ means testing a word beginning with $a$. Thus on the set of classes $Q=S/{\sim}$ we can define

$$
T_a([s])=[\delta_a(s)],\qquad \bar o([s])=o(s).
$$

**Why partition refinement works.** Start by grouping equal readings. On each pass, keep two states together only if they were together before and every button leads to matching previous groups. After $i$ passes, membership in the same group means agreement on every word of length at most $i$. This follows by removing the first button and applying the previous pass. Each strict refinement adds a group, so eventually the partition stops changing. It then accounts for all lengths. Any deterministic representation preserving every future reading must separate each distinguishable pair. This proves minimality in number of states, with all starts allowed.

### Word equivalence and the transition monoid

The induced map of a word is $T_w:Q\to Q$. For words $u,v$ the [query](../examples/law.json) asks whether

$$
T_u=T_v \iff \forall s\in S,\ \forall z\in A^*,\quad
o(\delta_{uz}(s))=o(\delta_{vz}(s)).
$$

**Proof.** Equality of maps means their endpoints from each start are in the same class. Expanding the definition of a class gives exactly the right side. Conversely, a difference in maps gives a starting class where the endpoints differ. Pick a raw state in it. The two endpoint classes have a distinguishing continuation $z$, yielding the checkable witness returned by the program.

The [trap](../examples/trap.json) illustrates why $z$ matters. $DD$ and $DDC$ both leave the light off from every start. Append $C$ and only the second lights up. Readings during the original words are outside this definition.

The maps form a **monoid**, a set with associative multiplication and an identity. Use execution order for multiplication, $f\cdot g=g\circ f$. Then $T_{uv}=T_u\cdot T_v$ and $T_\varepsilon$ is the identity. Equal maps can be substituted inside any prefix and suffix. Equivalently, the monoid is the set of words modulo this equality, with concatenation as multiplication.

For $k$ classes there are at most $k^k$ functions. Starting from the identity, append each generator to every newly reached map. Breadth-first traversal gives a shortest representative for each map, breaking ties alphabetically. Once closed, the table covers every word by induction on its length. A budget cutoff before closure supplies no such conclusion.

## 3. Reading the implementation

| Mathematics | JSON or Python |
|---|---|
| $o,\delta_a$ | World `see`, `do[a]` |
| $s\mapsto[s]$ | [partition](model.py), table `classes` |
| $\bar o,T_a$ | Table `see`, `step[a]` |
| $T_w$ and a shortest word for it | `maps[i]`, `words[i]` |
| Right multiplication by $T_a$ | `append[i][a]` |
| Separating experiment $(s,z)$ | `witness.start`, `witness.suffix` |
| Quotient consistency, distinguishability and closure | [check.py](check.py) |

The numbers assigned to maps are local indices. The mathematics is unchanged if the indices are consistently renamed.

## 4. Why the six-press experiment uses only 21 of 32 effects

There are $3^6=729$ words of length six. For each number $p$ of paints, erase them and look up the possible effects of exactly $6-p$ charges or drains. To reproduce the list, start with ID 0 at length zero. Replace each current ID by its two successors under C and D at each length, taking the union.

| Paint rotation | Possible paint counts | Battery IDs at six total presses | Count |
|---:|:---:|:---|---:|
| 0 | 0, 4 | 3, 4, 5, 6, 7 | 5 |
| 1 | 1, 5 | 1, 2, 3, 6, 7 | 5 |
| 2 | 2, 6 | 0, 3, 4, 5, 6, 7 | 6 |
| 3 | 3 | 1, 2, 3, 6, 7 | 5 |

The rows give $5+5+6+5=21$ distinct pairs. Hiding rotation takes the union of the ID lists, giving all eight battery functions.

**Cost model.** Reading every word separately takes $6\cdot729=4374$ button steps. Sharing prefixes takes $3+3^2+\cdots+3^6=1092$. For a whole transformation, direct evaluation on the quotient uses $k$ transition reads per step. A compiled ID uses one. Building the table and checking its compositions each require $3km$ class transitions for $m$ effects. The [experiment](experiment.py) counts selected operations. These formulas alone do not predict elapsed time, memory cost or discovery efficiency.
