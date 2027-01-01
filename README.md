# Terminal-Band Distribution Conjecture for Prime-Pattern Systems

**《筛到最后一层，素数还剩多少？——素数模式的末端因子分布猜想》**

Author: Han Xue (薛涵), with derivation, computation and drafting assistance from Astra.  
Preprint v0.1 · 2 January 2027

> **Status.** This is a conjecture and research programme. It does **not** prove Goldbach, twin primes, \(n^2+1\) primes, Legendre's conjecture, or their polynomial analogues. No novelty claim is made and the draft has not been peer reviewed or formally verified in Lean.

## Files

- [terminal-band-conjecture.md](terminal-band-conjecture.md) — full preprint.
- [terminal_band_probe.py](terminal_band_probe.py) — dependency-free finite verification for the four pattern families.
- [CITATION.cff](CITATION.cff) — citation metadata.
- [LICENSE](LICENSE) — Apache License 2.0.

## What the conjecture says

For a fixed admissible system of polynomial patterns, sieve every value up to its own cube root and remove square values. Each surviving non-prime cell is then either a prime or a product of two distinct primes. The conjecture fixes an `a`-threshold and proposes:

1. **Capacity C:** the number \(R\) of fully surviving rows satisfies
   \[
   R=M(\log M)^{-k+o(1)}.
   \]
2. **Terminal-band distribution S:** for every fixed \(a\le b<d\le1/2\),
   \[
   \frac{T_i(b,d)}{R}\longrightarrow \frac{L(b,d)}{1+c_a},
   \qquad
   L(b,d)=\log\frac{d(1-b)}{b(1-d)},\quad c_a=\log\frac{1-a}{a}.
   \]

The paper explains the exact meaning of the patterns, the conditional consequences, the average benchmark derived from the prime number theorem, and the remaining gaps.

## Reproduce the finite table

Requires Python 3 (standard library only):

```bash
python -I -B terminal_band_probe.py
```

The script is a finite numerical probe. Its output does not establish any asymptotic statement.

## Scope

The finite table in the paper covers thirteen parameter samples chosen in advance. The average theorem in §6 is a paper-level unconditional benchmark for a total ratio, not a pointwise theorem. The pointwise terminal-band law and the capacity estimate remain open.
