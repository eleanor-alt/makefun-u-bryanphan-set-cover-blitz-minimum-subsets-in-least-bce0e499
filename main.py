import os
import sys


def solve_component(universe, masks):
    elems = []
    u = universe
    while u:
        b = u & -u
        elems.append(b.bit_length() - 1)
        u ^= b
    neigh = {}
    degree = {}
    by_elem = {}
    for e in elems:
        bit = 1 << e
        nb = 0
        deg = 0
        lst = []
        for m in masks:
            if m & bit:
                nb |= m
                deg += 1
                lst.append(m)
        neigh[e] = nb
        degree[e] = deg
        by_elem[e] = lst
    # Static rarity weight of a subset: sum of 1/degree over its elements.
    # Used only to order branches that cover equally many new elements.
    cand = {}
    for e in elems:
        lst = []
        for m in by_elem[e]:
            w = 0.0
            u = m
            while u:
                b = u & -u
                w += 1.0 / degree[b.bit_length() - 1]
                u ^= b
            lst.append((m, w))
        cand[e] = lst

    # Greedy upper bound.
    unc = universe
    ub = 0
    while unc:
        best = 0
        best_gain = -1
        unc_pc = unc.bit_count()
        for m in masks:
            gain = (m & unc).bit_count()
            if gain > best_gain:
                best_gain = gain
                best = m
                if gain == unc_pc:
                    break  # one subset finishes the cover; cannot do better
        unc &= ~best
        ub += 1

    pc = universe.bit_count()
    # Lower bound: smallest t whose t largest subsets reach pc elements.
    sizes = sorted((m.bit_count() for m in masks), reverse=True)
    max_size = sizes[0] if sizes else 0
    acc = 0
    lb = 0
    for s in sizes:
        acc += s
        lb += 1
        if acc >= pc:
            break
    # Lower bound: packing (elements pairwise sharing no subset).
    order_pack = sorted(elems, key=lambda e: neigh[e].bit_count())
    rem = universe
    pack = 0
    for e in order_pack:
        if (rem >> e) & 1:
            pack += 1
            rem &= ~neigh[e]
            if not rem:
                break
    if pack > lb:
        lb = pack
    if lb >= ub:
        return ub

    order_deg = [(1 << e, e)
                 for e in sorted(elems,
                                 key=lambda e: (degree[e],
                                                neigh[e].bit_count()))]
    order_pk = [(1 << e, e) for e in order_pack]
    failed = {}  # uncovered mask -> largest k already proved impossible

    def dfs(unc, k):
        if not unc:
            return True
        if k == 0:
            return False
        if failed.get(unc, -1) >= k:
            return False
        if k == 1:
            for m in masks:
                if m & unc == unc:
                    return True
            failed[unc] = 1
            return False
        # Packing bound, smallest neighborhood first.
        rem = unc
        cnt = 0
        for bit, e in order_pk:
            if rem & bit:
                cnt += 1
                if cnt > k:
                    failed[unc] = k
                    return False
                rem &= ~neigh[e]
                if not rem:
                    break
        # Cover bound: some subset must add at least ceil(pc/k) new
        # elements, else k subsets cannot reach pc.  Early exit as soon
        # as one subset is big enough.  The pc > k * max_size test first
        # prunes hopeless nodes without scanning every subset.
        unc_pc = unc.bit_count()
        if unc_pc > k * max_size:
            failed[unc] = k
            return False
        need = (unc_pc + k - 1) // k
        for m in masks:
            if (m & unc).bit_count() >= need:
                break
        else:
            failed[unc] = k
            return False
        # Branch on the uncovered element held by the fewest subsets.
        for bit, e in order_deg:
            if unc & bit:
                break
        scored = sorted(((m & unc).bit_count(), w, m) for m, w in cand[e])
        kept = []
        for _, _, m in reversed(scored):
            r = m & unc
            dominated = False
            for kr in kept:
                if r | kr == kr:
                    dominated = True
                    break
            if not dominated:
                kept.append(r)
        for r in kept:
            if dfs(unc & ~r, k - 1):
                return True
        if failed.get(unc, -1) < k:
            failed[unc] = k
        return False

    for k in range(lb, ub):
        if dfs(universe, k):
            return k
    return ub


def solve_instance(universe, masks):
    union = 0
    uniq = set()
    for m in masks:
        if m:
            union |= m
            uniq.add(m)
    if union != universe:
        return -1
    masks = list(uniq)
    taken = 0

    # Reductions, repeated until none fires: subset dominance, essential
    # subsets (sole holder of some element), redundant elements (every
    # subset holding some other element also holds this one).
    while universe:
        masks.sort(key=int.bit_count, reverse=True)
        kept = []
        for m in masks:
            dominated = False
            for km in kept:
                if m | km == km:
                    dominated = True
                    break
            if not dominated:
                kept.append(m)
        masks = kept

        elems = []
        u = universe
        while u:
            b = u & -u
            elems.append(b.bit_length() - 1)
            u ^= b
        cover = {}
        essential = set()
        for e in elems:
            bit = 1 << e
            c = 0
            sole = -1
            deg = 0
            for i, m in enumerate(masks):
                if m & bit:
                    c |= 1 << i
                    sole = i
                    deg += 1
            cover[e] = c
            if deg == 1:
                essential.add(sole)
        if essential:
            covered = 0
            for i in essential:
                covered |= masks[i]
            taken += len(essential)
            universe &= ~covered
            if not universe:
                return taken
            masks = list({m & universe for m in masks} - {0})
            continue

        elems.sort(key=lambda e: cover[e].bit_count())
        minimal = []
        for e in elems:
            ce = cover[e]
            redundant = False
            for f in minimal:
                if cover[f] | ce == ce:
                    redundant = True
                    break
            if not redundant:
                minimal.append(e)
        if len(minimal) < len(elems):
            new_universe = 0
            for e in minimal:
                new_universe |= 1 << e
            universe = new_universe
            masks = list({m & universe for m in masks} - {0})
            continue
        break

    if not universe:
        return taken

    # Split into connected components (elements linked by sharing a subset).
    neigh = {}
    u = universe
    while u:
        b = u & -u
        e = b.bit_length() - 1
        nb = 0
        for m in masks:
            if m & b:
                nb |= m
        neigh[e] = nb
        u ^= b
    total = taken
    rem = universe
    while rem:
        seed = rem & -rem
        comp = seed
        frontier = seed
        while frontier:
            expand = 0
            f = frontier
            while f:
                b = f & -f
                expand |= neigh[b.bit_length() - 1]
                f ^= b
            frontier = expand & ~comp
            comp |= frontier
        comp &= universe
        rem &= ~comp
        sub = [m for m in masks if m & comp]
        total += solve_component(comp, sub)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    try:
        for entry in os.listdir(in_dir):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        data = sys.stdin.buffer.read()
    else:
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()

    nums = list(map(int, data.split()))
    if not nums:
        answers = []
    else:
        answers = []
        p = 1
        for _ in range(nums[0]):
            u_count = nums[p]
            m_count = nums[p + 1]
            p += 2
            masks = []
            for _ in range(m_count):
                k = nums[p]
                p += 1
                mask = 0
                for _ in range(k):
                    mask |= 1 << nums[p]
                    p += 1
                masks.append(mask)
            answers.append(str(solve_instance((1 << u_count) - 1, masks)))
    out = ("\n".join(answers) + "\n") if answers else ""
    if name is None:
        sys.stdout.write(out)
    else:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(out)


if __name__ == "__main__":
    main()
