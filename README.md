# Erdős #379 — prime powers dividing binomial rows: exact S(n) to n=20000

Finite partial result only. Erdős #379 (limsup S(n)=infinity, S(n) the largest s such that every C(n,k), 1<=k<n, is divisible by p^s for some prime p depending on k) was solved affirmatively by Cambie, Kovač and Tao; Erdős Problem a Day lists prize none. This package is not a solution
of the original problem and claims no prize.

## Result

S(n) computed exactly for all 2<=n<=20000 (`table.csv`, with first argmin k<=n/2 and argmin count in the half-range). Distribution: S=1 for 16257 values, S=2 for 3571, S=3 for 163, S=4 for 8. Records: S(2)=1, S(9)=2, S(256)=3, S(4375)=4; the eight n<=20000 with S(n)=4 are 4375, 6561, 8192, 13122, 13125, 15625, 16384, 19712 (`results.json`).

## Method

`solver.c` sweeps k=1..floor(n/2) (symmetry C(n,k)=C(n,n-k)) maintaining prime exponents of C(n,k) via C(n,k)=C(n,k-1)(n-k+1)/k with precomputed factor lists; S(n)=min_k max_p v_p(C(n,k)). Computation run under `nice -n 10`.

## Verification (adversarial)

`verify.py` is independent: Kummer carry counts for v_p(C(n,k)) for all n<=300, exact `math.comb` factorisation for n<=60, tamper control (S(256) altered) rejected. See `ADVERSARIAL.md`. Clean-copy `./run.sh` regenerates
the table, summary and verifier output.

## Novelty check (2026-12-25, dated search, not priority proof)

Erdős Problem a Day #379: "NOBODY HAS SENT US AN ATTEMPT YET", prize none. A December 11, 2026 Lean formalisation of the known Cambie–Kovač–Tao proof was located (OpenAgentSwarms) and is not duplicated here. No December-2026 Zenodo/DataCite record for #379 located; no OEIS sequence for S(n) located. Strict "untouched" does not hold (solved problem, classical literature); only the exact table to 20000 is claimed.
