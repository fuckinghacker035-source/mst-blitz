import os


def main():
    name = os.listdir("/input")[0]
    nums = list(map(int, open("/input/" + name, "rb").read().split()))
    n, m = nums[0], nums[1]
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for i in order:
        u = us[i]
        v = vs[i]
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
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += ws[i]
        taken += 1
        if taken == n - 1:
            break
    ans = total if taken == n - 1 else -1
    stem = name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(ans))
        f.write("\n")


main()
