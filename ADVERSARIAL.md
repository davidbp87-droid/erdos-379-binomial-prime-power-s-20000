# Adversarial self-audit — #379
- Symmetry: min over k=1..n-1 equals min over k<=n/2 since C(n,k)=C(n,n-k); argmin count is explicitly half-range only.
- Sweep transition order (multiply then divide) checked by Kummer verifier n<=300.
- Exponent-frequency curmax maintenance: freq[0] seeded large so curmax never drops below true max while a prime with that exponent exists; Kummer check would catch errors.
- Novelty: Dec 2026 Lean formalisation disclosed; no priority claim.
- Negative control: tampered S(256) rejected.
