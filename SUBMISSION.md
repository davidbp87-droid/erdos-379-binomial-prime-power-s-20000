# Submission — Erdős Problem #379 (finite exact result)

- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-25
- Publish consent: yes
- Repository: https://github.com/davidbp87-droid/erdos-379-binomial-prime-power-s-20000
- AI disclosure: prepared with Muse Spark 1.3. David Balsa did not
  personally check this work. It has not been peer reviewed.

## Claim

Finite partial result only — not a solution of #379 and no prize claim.

S(n) exact for 2<=n<=20000; distribution 16257/3571/163/8 for S=1/2/3/4; first S=4 at n=4375, eight such n in range.

## How to check

    ./run.sh          # regenerate table + summary + verifier
    python3 verify.py # independent check + negative control

Novelty check 2026-12-25: Erdős Problem a Day #379: "NOBODY HAS SENT US AN ATTEMPT YET", prize none. A December 11, 2026 Lean formalisation of the known Cambie–Kovač–Tao proof was located (OpenAgentSwarms) and is not duplicated here. No December-2026 Zenodo/DataCite record for #379 located; no OEIS sequence for S(n) located. Strict "untouched" does not hold (solved problem, classical literature); only the exact table to 20000 is claimed.
