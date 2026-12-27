# math2-for-dummies

Liquid Wood Labs · Prototype 0.1 · 27 December 2026

[Mathematical results catalog](catalog/README.md) · 72 entries from seven repositories · [JSON excerpts](catalog/results.json)

**When do two sequences of actions have the same effect?**

This is a worked example of **Moore machine minimization** and **transformation monoids**. The first step identifies states that no future button sequence can distinguish. The second lists the functions those sequences produce on the remaining states.

[Read the mathematics and proofs](MATHEMATICS.md) · [Machine entry point](math2.json) · [World](examples/battery.json) · [Function table](examples/table.json) · [Results](results.json)

## The first surprise

The battery has three charge levels and four paint colors. The light turns on only when full. The machine gets twelve anonymous states, their light readings and a table of what each button does. It gets no concepts of charge or color.

It discovers **three states worth remembering**. Two would be tempting because the light can only be on or off. But try this.

| Starting condition | Light now | After pressing charge |
|---|---|---|
| Empty | Off | Off |
| Half full | Off | On |
| Full | On | On |

That one extra press shows why today's reading loses information about tomorrow. Color, meanwhile, can disappear completely. No sequence of buttons ever makes it affect the light.

The machine also discovers **eight effects**. Every possible button sequence, even a million presses long, means exactly one of those eight things in this world. Each effect gets a short name and a shortest way to produce it. For example, charging twice fills the battery from anywhere. Draining twice then charging once always leaves it half full. So does charging twice then draining once. The machine can substitute one for the other inside any longer sequence.

Now [change only the observer](examples/visible.json) so it sees the exact state. The same buttons produce **12 distinguishable states and 32 effects**. The law that paint can be erased is now false.

## Run it

Python 3.10+ from the repository root. No packages, network, model or account needed.

```sh
python3 math2.py compile examples/battery.json > battery-table.json
python3 math2.py check examples/battery.json battery-table.json
python3 math2.py ask examples/battery.json battery-table.json examples/law.json
python3 math2.py ask examples/battery.json battery-table.json examples/trap.json
python3 math2.py compile examples/visible.json > visible-table.json
python3 math2.py ask examples/visible.json visible-table.json examples/law.json
python3 -m unittest -v
python3 experiment.py
```

The three answers are true, false, false. For the trap, start at state 0, run either side and press charge once more. One light stays off and the other turns on. A rejected request writes a JSON error to stderr and exits with status 1. Budget exhaustion gives no verdict.

## The algorithm

The fixed primitives are observation, action and succession. The machine chooses the distinctions and the vocabulary. Equality depends on what the observer can ever learn. The observer and allowed actions are supplied by the experimenter.

1. **State minimization.** Group states by current reading. Split a group whenever some button sends its members into different groups. Repeat until stable.
2. **Expressions.** A list of actions runs left to right. The empty list does nothing. Joining lists composes their effects.
3. **Equality.** Two expressions agree when every starting state gives the same final reading after every common continuation, including stopping immediately. Intermediate readings within an expression are private. Duration, energy and action history are invisible unless modeled in the world.
4. **Enumeration.** Start with the empty effect. Append every button to each new effect. Keep a new ID only when the resulting map on groups is new. The first word reaching it becomes its shortest spelling. IDs are local to the checked table.
5. **Calculation.** Start at ID 0. For each action a, replace ID i with `append[i][a]`. Equal IDs license substitution. A failed equality returns an experiment that distinguishes the two sides.

This is deterministic automaton minimization followed by construction of a transformation monoid (a set of effects closed under composition, including doing nothing). These are established mathematics. The research bet is that discovering a useful vocabulary can be made into a measurable machine task. This version fixes the discovery algorithm. It has no general theorem prover or autonomous language designer.

## Why finite checking covers infinitely many words

The [checker](check.py) verifies that every raw state has the promised reading and each action reaches the promised class. So one correct step preserves the correspondence. Repeating the argument covers any finite number of steps. Independently, the checker starts with same-reading pairs and eliminates pairs that a button can distinguish, directly or later. Every distinct class pair must be eliminated.

It checks the empty effect and every possible one-button extension of every effect. Every extension stays in the table and has the correct map. By the same repeated-step argument, no longer word can escape. Distinct maps disagree somewhere, and the pair check guarantees a distinguishing continuation there. The checker also checks reachability and shortest spellings in sorted breadth-first order.

This is a finite Python certificate with an explicit trust boundary in [math2.json](math2.json). A faulty world description can pass. Nobody has proved this implementation correct in Lean.

## Does the vocabulary pay for itself?

[Experiment 01](experiment.py) runs every six-button word on both worlds. All 17,496 raw endpoints agreed with the two derived representations after mapping to classes. The tests separately compare 11,250 word pairs on 50 seeded small worlds with a raw-state search and replay every negative witness.

| Per world, 729 words | Light only | Exact state |
|---|---:|---:|
| Direct simulation on reduced states, transition reads | 13,122 | 52,488 |
| Same with shared prefixes | 3,276 | 13,104 |
| Compiled IDs, transition reads | 4,374 | 4,374 |
| Compiled IDs with shared prefixes | 1,092 | 1,092 |
| Extra class transitions to build and check composition | 144 | 2,304 |
| Compact table bytes | 617 | 3,160 |

The shared-prefix counts are calculated for a traversal that visits every prefix once. Lookups count one transition per class for direct evaluation and one per ID for compiled evaluation. The result is a map on all classes, available by reference for IDs. For one known start, direct simulation already uses one transition per button.

**A conventional shortcut beats the naive compiled run on the light task.** Reusing prefixes costs 3,276 reads against 4,374. Both approaches can use that shortcut. These are operation counts, excluding partitioning, other checks, allocation, indexing, I/O and memory traffic. No end-to-end speed claim follows. With k classes there can be up to k^k maps. A single query may be cheaper to simulate directly. The effect limit bounds table entries, not total runtime or bytes.

## Where to go next

[Universe Generator](https://github.com/bjoern-janson/universe-generator) motivates the observer question. [Hexcore](https://github.com/bjoern-janson/hexcore) motivates charging for discovery, retention and reuse.

The next test is to let the machine choose among direct simulation, cached prefixes and a full effect vocabulary under fixed time and memory limits. Freeze the choice before revealing new queries. Count construction, verification, translation and storage. Reject any incorrect answer. If a fixed conventional strategy matches or beats the chooser across new worlds at equal resources, record the loss and keep the simpler method.
