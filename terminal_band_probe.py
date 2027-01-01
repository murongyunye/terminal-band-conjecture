from math import isqrt, log
from itertools import product


def factors(limit):
    f = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if f[p] == p:
            for n in range(p*p, limit + 1, p):
                if f[n] == n:
                    f[n] = p
    return f


def state(n, f):
    p = f[n]
    if p == n:
        return 'P'
    if p**3 <= n or p*p == n:
        return '-'
    assert f[n//p] == n//p
    return 'L' if p**5 < n**2 else 'U'


def measure(name, t, rows, f):
    k = len(rows[0])
    counts = {''.join(key): 0 for key in product('PLU', repeat=k)}
    for row in rows:
        key = ''.join(state(n, f) for n in row)
        if '-' not in key:
            counts[key] += 1
    total = sum(counts.values())
    low = sum(key.count('L')*v for key,v in counts.items())
    high = sum(key.count('U')*v for key,v in counts.items())
    primes = counts['P'*k]
    both = sum(v for key,v in counts.items() if 'P' not in key)
    assert k in (1, 2)
    assert primes - (k-1)*both == total - low - high
    print(name,t,len(rows),total,low,high,primes,both,round(low/(k*total),4),round(high/(k*total),4))


if __name__ == '__main__':
    f = factors(2_000_001)
    print('predictions',log(4/3)/(1+log(2)),log(3/2)/(1+log(2)))
    print('pattern parameter rows R L U allP allB L/kR U/kR')
    for n in (100000, 500000, 1000000, 1999998):
        measure('Goldbach', n, [(x,n-x) for x in range((n+3)//4,3*n//4+1)], f)
    for m in (25000,125000,500000):
        measure('Twin',m,[(x,x+2) for x in range(m,2*m)],f)
    for s in (256,512,700):
        measure('Quadratic',s,[(x*x+1,) for x in range(s,2*s)],f)
        measure('Legendre',s,[(s*s+x,) for x in range(1,2*s+1)],f)
