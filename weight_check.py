"""Exact finite test of the two-wire to one-wire weight identity on a 1 x 1 x 3 box."""
from collections import Counter
from itertools import combinations, product


sites = [(0, 0, z) for z in (-1, 0, 1)]
bonds = set()
for v in sites:
    for axis, direction in product(range(3), (-1, 1)):
        w = list(v)
        w[axis] += direction
        bonds.add(tuple(sorted((v, tuple(w)))))
bonds = sorted(bonds)
index = {bond: i for i, bond in enumerate(bonds)}
edge_count = len(bonds)
mask = (1 << edge_count) - 1

# Build the seam-touching edges and square adjacency in the original 3D geometry.
neighbors = [0] * edge_count
seam_neighbors = 0
for a, b in combinations(range(3), 2):
    for vertex in product(range(-1, 2), range(-1, 2), range(-2, 3)):
        corners = []
        for da, db in [(0, 0), (1, 0), (1, 1), (0, 1)]:
            u = list(vertex)
            u[a] += da
            u[b] += db
            corners.append(tuple(u))
        square = 0
        seam = False
        for u, v in zip(corners, corners[1:] + [corners[0]]):
            edge = tuple(sorted((u, v)))
            if edge in index:
                square |= 1 << index[edge]
            elif {u[2], v[2]} == {-1, 0}:
                seam = True
        if seam:
            seam_neighbors |= square
        for i in range(edge_count):
            if square & (1 << i):
                neighbors[i] |= square


def endpoint(v):
    if v in sites:
        return sites.index(v)
    return 3 if v[2] >= 0 else 4


endpoints = [(endpoint(v), endpoint(w)) for v, w in bonds]
q = 3
two_color = Counter()
wired_sums = [0] * (1 << edge_count)
separating_count = 0
attached_count = 0
for closed in range(1 << edge_count):
    labels = list(range(5))
    for i, (a, b) in enumerate(endpoints):
        if not closed & (1 << i):
            x, y = labels[a], labels[b]
            if x != y:
                labels = [x if z == y else z for z in labels]
    separated = labels[3] != labels[4]
    count = len(set(labels))
    bond_weight = 4 ** (edge_count - bin(closed).count("1"))
    wired_sums[closed] = bond_weight * q ** (count - separated)
    if not separated:
        continue
    separating_count += 1
    interface = closed & seam_neighbors
    frontier = interface
    while frontier:
        edge_bit = frontier & -frontier
        extra = neighbors[edge_bit.bit_length() - 1] & closed & ~interface
        interface |= extra
        frontier = (frontier ^ edge_bit) | extra
    if closed != interface:
        attached_count += 1
    two_color[interface] += bond_weight * q ** count

# Sum one-wire weights over all closed subsets of every allowed set.
for i in range(edge_count):
    bit = 1 << i
    for closed in range(1 << edge_count):
        if closed & bit:
            wired_sums[closed] += wired_sums[closed ^ bit]

for interface, weight in two_color.items():
    forbidden = seam_neighbors
    labels = list(range(5))
    for i, (a, b) in enumerate(endpoints):
        if interface & (1 << i):
            forbidden |= neighbors[i]
        else:
            x, y = labels[a], labels[b]
            labels = [x if z == y else z for z in labels]
    assert labels[3] != labels[4]
    assert weight * 4 ** bin(interface).count("1") == (
        q ** (len(set(labels)) - 1) * wired_sums[mask ^ forbidden]
    )

print(f"{edge_count} bonds, {1 << edge_count} patterns, {separating_count} separating")
print(f"{attached_count} with additional closed edges, {len(two_color)} interface identities passed")
