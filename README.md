# knapsack-blitz

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/iskananik92-hub/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/iskananik92-hub/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in pure Python 3.13 (standard library only). Entry
for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty ($2, 3 paid places).

## Run it

```sh
python3 main.py            # reads /input/<id>.in, writes /output/<id>.out
python3 main.py in/ out/   # local testing with custom directories
```

## How it works

Each case is solved by the cheapest exact method its bounds allow:

- every usable item fits in the capacity — their total value (O(n))
- n ≤ 30 — meet in the middle, both halves Pareto-pruned
- n × W ≤ 2,000,000 — DP over capacities, as list-comprehension slice updates
- n × total value ≤ 2,000,000 — DP over values (min weight per value)
- otherwise — Pareto-frontier DP (fallback; the brief guarantees it is never needed)

The DP inner loops use a walrus conditional instead of `max()` or an
explicit index loop — measured ~2.5× faster than `max()` and ~1.5× faster
than the explicit loop on the same case.

## Tests

- All 4 public examples pass (ex1-brief, ex2-brief, ex3-edges, p1-practice).
- 600 random small cases match a brute-force subset enumeration exactly.
- Value-DP and frontier paths match the frontier/brute-force results on
  200 trials each.
- Hidden-test-like benchmarks on this machine: N=150/W=8000 in 0.08s,
  N=20,000/W=60 in 0.07s, N=500 tiny values in 0.05s, meet-in-the-middle
  N=30 in 0.05s, 1,500 small cases in 0.02s — all far inside the 1.5–1.6s
  caps, even at the grader's slower speed.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
