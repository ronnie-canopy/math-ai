"""Codex. Exact K4 game and real vector projection checks."""
from itertools import combinations

from sympy import Matrix
from sympy import Rational as Q


def projection(X):
    n = X.cols
    P = X.T*(X*X.T).inv()*X
    assert P*P == P
    assert sum(P[i, i]*(1-P[i, i]) for i in range(n)) == 2*sum(
        P[i, j]**2 for i, j in combinations(range(n), 2))
    for mask in range(1<<n):
        S = [i for i in range(n) if mask>>i&1]
        T = [i for i in range(n) if not mask>>i&1]
        rank = X[:, S].rank()
        assert sum(P[i, i] for i in S)+sum(P[i, j]**2 for i in S for j in T) <= rank
        if not T:
            assert P.trace() == rank
    return P


def run():
    edges = list(combinations(range(4), 2))
    X = Matrix(3, 6, lambda i, j: int(edges[j][0] == i)-int(edges[j][1] == i))
    P = projection(X)
    assert all(P[i, i] == Q(1, 2) for i in range(6))
    adj = [(i, j) for i, j in combinations(range(6), 2) if set(edges[i]) & set(edges[j])]
    assert len(adj) == 12
    cuts = []
    for mask in range(64):
        S = {i for i in range(6) if mask>>i&1}
        T = set(range(6))-S
        r = X[:, sorted(S)].rank()
        I = r+X[:, sorted(T)].rank()-3
        cuts.append(I)
        assert 6*(len(S)-r) <= len(S)+sum(i in S and j in S for i, j in adj)
        assert sum((i in S) != (j in S) for i, j in adj) <= 4*I
    assert max(cuts) == 3
    projection(Matrix([[1, 2, 0, 0, 1, 1, 0], [0, 0, 1, 0, 1, -1, 0], [0, 0, 0, 1, 1, 1, 0]]))
    projection(Matrix([[1, 1, 1, 1, 1]]))
    print("PASS: K4 games, projection certificates on 224 subsets")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
