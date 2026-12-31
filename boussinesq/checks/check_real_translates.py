"""Paper 0R, Section 3. Count translates for Conjecture 3 in the journal Bernatska-Skrypnyk.

With imaginary a-periods, put H = 2 Re(tau) mod 2. Enumerate the real
two-torsion and cluster by the two directions separately. Compare with
rank for both printed examples, split elliptic products and every symmetric
binary matrix through genus four. A nonzero shift need not be independent.
This is an exact lattice test, without theta evaluation or period integration.
"""

from itertools import combinations_with_replacement, product


def counts(rows: tuple[int, ...]) -> tuple[int, int]:
    """Rows and characteristics are bit masks. For symmetric H rows are columns."""
    g = len(rows)
    vectors = range(1 << g)
    image = {0}
    for row in rows:
        image |= {x ^ row for x in image}
    # (a + tau b)/2 in normalized coordinates. Conjugation fixes
    # the characteristic iff Hb = 0. Along iR^g only b matters.
    # Along R^g the imaginary part modulo periods is indexed by
    # (2a + Hb) mod (4Z^g + 2H Z^g), using an integral lift of H.
    real, imaginary = set(), set()
    for b in vectors:
        hb = [(row & b).bit_count() for row in rows]
        if any(entry % 2 for entry in hb):
            continue
        offset = sum((entry // 2 % 2) << j for j, entry in enumerate(hb))
        for a in vectors:
            real.add(min(a ^ offset ^ y for y in image))
            imaginary.add(b)
    predicted = (1 << g) // len(image)
    assert len(real) == len(imaginary) == predicted
    return predicted, sum(1 << j not in image for j in range(g))


def main() -> None:
    assert counts((0,)) == (2, 1)
    assert counts((1,)) == (1, 0)
    # First column is the least significant bit. Eq. (80) in the second example.
    assert counts((6, 7, 3)) == (1, 0)
    assert counts((7, 5, 7)) == (2, 2)
    tested = 0
    for g in range(1, 5):
        indices = list(combinations_with_replacement(range(g), 2))
        for bits in product((0, 1), repeat=len(indices)):
            rows = [0] * g
            for (i, j), bit in zip(indices, bits, strict=True):
                rows[i] |= bit << j
                rows[j] |= bit << i
            counts(tuple(rows))
            tested += 1
    print(f"{tested} symmetric matrices. Journal counts 1 and 2 in each direction.")
    print("ALL PASS")


if __name__ == "__main__":
    main()
