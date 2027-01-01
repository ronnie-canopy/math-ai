"""Exact peak decomposition for #237. Exhaust short walks with flat steps,
overshoots and incomplete end runs. Test both kernel directions, cutoff heights
and the stopped-variance accounting. No simulated spectral measures.
"""
from itertools import accumulate, pairwise, product


def partition(z, a):
    # A final extremely high, low, high triple closes the last basin.
    m = max(map(abs, z))+2*a
    path = z+[m, -m, m]
    start = 0
    low = True
    extrema = []
    end = 0
    for i, v in enumerate(path):
        if (low and v < path[start]) or (not low and v > path[start]):
            start = i
        if abs(v-path[start]) >= a:
            extrema.append(start)
            start = i
            low = not low
        if i == len(z)-1:
            end = len(extrema)
    return path, extrema, end


def check_walk(z, a):
    path, extrema, end = partition(z, a)
    n = len(z)-1
    last = 0
    for i in range(0, len(extrema)-2, 2):
        left, peak, right = extrema[i:i+3]
        assert path[peak] >= max(path[left], path[right])+a
        if i+3 <= end:
            assert right <= n
        for j in range(left, peak+1):
            assert max(path[left:j+1])-path[j] <= a
        for j in range(peak, right+1):
            assert path[j]-min(path[peak:j+1]) <= a
        last = right
    assert last >= n
    for j in range(extrema[0]+1):
        assert path[j]-min(path[:j+1]) <= a
    # Verify the telescoping identities with increments before reflection.
    d = count = squares = linear = lost = lost2 = reset = reset2 = 0
    for x, y in pairwise(z):
        step = (y-x)*(-1)**count
        linear += step
        squares += step**2+2*d*step
        d += step
        if d < 0:
            lost -= d
            lost2 += d*d
            d = 0
        if d >= a:
            reset += d
            reset2 += d*d
            d = 0
            count += 1
    assert count == end and d == linear+lost-reset and d*d == squares-lost2-reset2


def main():
    for steps in product((-2, 0, 1), repeat=8):
        z = list(accumulate(steps, initial=0))
        for a in (1, 2, 3, 5):
            check_walk(z, a)
    for m in range(1, 21):
        assert 6*sum(p*p for p in range(m, 0, -2)) == m*(m+1)*(m+2)
    print("ALL PASS")


if __name__ == "__main__":
    main()
