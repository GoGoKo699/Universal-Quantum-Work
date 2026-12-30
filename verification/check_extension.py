"""Check a family with escaping energy and no limiting state in the family."""
from math import log, log1p, expm1


def h(q):
    return -q*log(q)-(1-q)*log1p(-q)


def example(n, defect=0.75):
    # Hamiltonian, beta and battery gap all in unit conventions.
    # The limiting state is |1>, not the vacuum.
    m = n**4 + 1
    q = defect / (m-1)
    tv = -expm1(n*log1p(-q))
    gap = q*(m-1) - h(q)
    assert abs(q*m-defect) < 1/n**3
    assert tv <= n*q*(1+1e-10)
    cap = 1 + defect - log(-expm1(-1))
    limit_rate = 1 - log(-expm1(-1))
    gamma = 1/n**0.5
    bound = (n*limit_rate - log(-expm1(-gamma))) / ((1-gamma)*n)
    shortfall = limit_rate + gap - bound - cap*tv
    assert shortfall <= defect
    return tv, gap, shortfall


if __name__ == "__main__":
    for n in (10,100,1000,10000,100000):
        values = example(n)
        print(n, *[round(x,10) for x in values])
    assert values[0] < 1e-12 and values[2] > 0.74
    assert values[2] > 0.75/2
