import os


def main():
    name = os.listdir("/input")[0]
    data = open("/input/" + name, "rb").read()
    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]
    edges = [(nums[i + 2], nums[i], nums[i + 1]) for i in range(2, 2 + 3 * m, 3)]
    edges.sort()
    parent = list(range(n))
    rank = [0] * n
    total = 0
    taken = 0
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += w
        taken += 1
        if taken == n - 1:
            break
    ans = total if taken == n - 1 else -1
    stem = name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(ans))
        f.write("\n")


main()
