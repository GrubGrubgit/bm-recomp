# Manual vec007A entry: bank6 B94D (type-141 +3 init path to B965)

ROM B94D: A5 49 4A 90 0B A9 A0 85 50 A9 20 85 47 4C 65 B9 (init, like B91D
but immediates A0/20 vs A0/A0 and target B965 vs B935) + LB95D: A9 60 85 50
A9 60 85 47 falling into B965 (LDY 18 / JSR E1BD / LDA 00 / STA 51,52 /
LDA 1D / JSR A2E9 / LDA 8E / STA 46 / RTS). +3 twin of B94A direct (JMP B979).
Type 141 word[141]=B94A, +3=B94D. L1 top-row survey traps B94D naturally.

Regen: lift.py b94d.snip OUT b6 entry_B94D,entry_B965 "" (off + enforce;
enf wraps JSRs with unwind guards, off does not). Splice via wp_b94x.py
(body B94D only, discard duplicate B965; guarded case after B94A).
