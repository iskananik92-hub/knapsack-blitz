#!/usr/bin/env python3
"""Exact 0/1 knapsack solver for the make.fun Knapsack Blitz bounty.

Reads a batch of cases from /input/<id>.in and writes one answer per case
to /output/<id>.out. Standard input is closed and standard output is not
read, so all I/O goes through those files.

Per case the solver picks the cheapest exact method the case's bounds
allow (the brief guarantees every case meets at least one of them):

  * every usable item fits            -> their total value (O(n))
  * n <= 30                            -> meet in the middle
  * n * W <= 2,000,000                 -> DP over capacities
  * n * total_value <= 2,000,000       -> DP over values
  * otherwise                          -> Pareto-frontier DP (fallback)

The DPs run as list-comprehension slice updates, which is the fastest
pure-Python form of the classic loop: the right-hand side is built fully
before the slice is assigned, so no item is ever reused in one pass.
"""

import os
import sys
from bisect import bisect_right
from heapq import merge

CAP = 2_000_000


def dp_capacity(items, W):
    """Max value for each capacity 0..W; dp[w] = best value with weight <= w."""
    dp = [0] * (W + 1)
    for wt, val in items:
        dp[wt:] = [a if a >= (c := b + val) else c
                   for a, b in zip(dp[wt:], dp)]
    return dp[W]


def dp_value(items, W, total_v):
    """Min weight to reach each value 0..total_v; answer is the largest
    value whose min weight fits in W."""
    inf = 1 << 62
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    for wt, val in items:
        dp[val:] = [a if a <= (c := b + wt) else c
                    for a, b in zip(dp[val:], dp)]
    for v in range(total_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def meet_in_middle(items, W):
    """Exact meet in the middle for n <= 30."""
    half = len(items) // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        sums = [(0, 0)]
        for wt, val in part:
            sums += [(w + wt, v + val) for (w, v) in sums if w + wt <= W]
        return sums

    left_sums = subsets(left)
    # Pareto-prune the left half too: keep only subsets no other subset
    # beats (same weight, more value), so the binary-search loop below
    # runs over the frontier instead of all 2^(n/2) subsets.
    left_sums.sort(key=lambda p: p[0])
    pruned = []
    best = -1
    for w, v in left_sums:
        if v > best:
            if pruned and pruned[-1][0] == w:
                pruned[-1] = (w, v)
            else:
                pruned.append((w, v))
            best = v
    left_sums = pruned
    right_sums = subsets(right)
    right_sums.sort(key=lambda p: p[0])
    # Pareto frontier of the right half: weights ascending, values strictly
    # increasing, so a binary search finds the best complement for a weight.
    rw = []
    rv = []
    best = -1
    for w, v in right_sums:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left_sums:
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def frontier(items, W):
    """Pareto-frontier DP: keep only (weight, value) pairs no other pair
    beats. Used only when no other bound applies."""
    pts = [(0, 0)]
    for wt, val in items:
        cand = [(w + wt, v + val) for (w, v) in pts if w + wt <= W]
        new = []
        best = -1
        for w, v in merge(pts, cand):
            if v > best:
                if new and new[-1][0] == w:
                    new[-1] = (w, v)
                else:
                    new.append((w, v))
                best = v
        pts = new
    return pts[-1][1] if pts else 0


def solve_case(items, W):
    """items: list of (weight, value); weights >= 1, values >= 0."""
    usable = [(w, v) for (w, v) in items if w <= W and v > 0]
    n = len(usable)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    if n <= 30:
        return meet_in_middle(usable, W)
    nw = n * W
    nv = n * total_v
    cap_ok = nw <= CAP
    val_ok = nv <= CAP
    if cap_ok and (not val_ok or nw <= nv):
        return dp_capacity(usable, W)
    if val_ok:
        return dp_value(usable, W, total_v)
    if cap_ok:
        return dp_capacity(usable, W)
    return frontier(usable, W)


def solve_file(path):
    with open(path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        out.append(str(solve_case(items, W)))
    return "\n".join(out) + "\n"


def main():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else "/input"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "/output"
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    os.makedirs(out_dir, exist_ok=True)
    for name in names:
        result = solve_file(os.path.join(in_dir, name))
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write(result)


if __name__ == "__main__":
    main()
