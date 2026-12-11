import os
import sys


def solve(data: bytes) -> int:
    it = map(int, data.split())
    try:
        n = next(it)
        m = next(it)
    except StopIteration:
        return -1
    if n <= 1:
        return 0
    edges = []
    append = edges.append
    for _ in range(m):
        try:
            u = next(it); v = next(it); w = next(it)
        except StopIteration:
            break
        if u != v:
            append((w, u, v))
    edges.sort()
    parent = list(range(n))
    size = [1] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return total
    return -1


def main() -> None:
    inp = os.environ.get("MST_INPUT")
    out = os.environ.get("MST_OUTPUT")
    if not inp:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        inp = os.path.join("/input", names[0])
        if not out:
            out = os.path.join("/output", names[0][:-3] + ".out")
    with open(inp, "rb") as f:
        data = f.read()
    ans = solve(data)
    if out:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w") as f:
            f.write(str(ans) + "\n")
    else:
        sys.stdout.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
