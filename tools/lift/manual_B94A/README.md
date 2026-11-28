# Manual vec007A entry: bank6 B94A (type-141 direct-path thunk to B979)

ROM B94A: 4C 79 B9 = JMP $B979 (RTS terminating B965 flow). Direct-path twin;
+3 twin B94D is the init path (separate manual). Same family as B91A/A1F1/B2EC.
Type 141 verified in ROM table at bank6+2: word[141]=B94A. L1 top-row
Right survey traps vec007A-unmapped B94D (the +3 twin) naturally; direct
B94A trapped via synthetic injection ($15=1) and would trap naturally when
type-141 dispatches direct. Fix both.

Regen: lift.py b94a.snip OUT b6 entry_B94A,entry_B979 "" (off + enforce).
Splice via wp_b94x.py (decls B94A both blocks + B979 helper full block;
bodies B94A+B94D before B965 + B979 before B97A; guarded cases after B91D;
ADDRMAP B949/B94A/B94D + B965/B979/B97A; PROV entries; vec B91D/B94A/B94D).
