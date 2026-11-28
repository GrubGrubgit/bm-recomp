# Manual vec007A entry: bank6 B91A (type-140 direct-path thunk to B949)

## Why manual
Port trapped vec007A-unmapped v=B91A swbank=6 (area 8 dungeon L1).
Bank6 behavior table word[140] at $8002+2*139 holds B91A; LC9AE $15-path
adds +3 only when $15==0, here the direct vector B91A was computed.
B91A was never observed by edge/St tracers (only the +3 twin B91D was),
so vec007A.txt had no case and the lift never seeded it. Same coverage-gap
family as A1F1 (type-70 direct path to A201) and B2EC (type-125 direct
path to B308) and B4A3/B58B (bank6 trampolines).

## ROM decode (bank6, 3 bytes B91A-B91C)
B91A: 4C 49 B9 = JMP $B949 (direct-path thunk; +3 twin B91D is the init
path and is already lifted as b6_entry_B91D). B949 is a lone RTS (60)
terminating the B935 flow, so the B91A body is just the thunk (call
B949 + return). Off/enf identical (no JSR, no unwind wraps), matching
the A1F1 trampoline shape byte for byte (double nmi_poll, cycles += 3,
call + return, dead fallthrough tail).

## Hardware legitimacy
JMP $B949 is unconditional ROM code on the taken path: the game computed
B91A from its own behavior table (type 140 verified in ROM table at
bank6+2: word[140]=B91A) with the actor live in slots. Mesen executes
the same bytes. L1 survey reproduces the trap headless before the fix.

## Cases
vec007A bank6 guarded case for B91A (0xB9xx collides with bank4 code
range, same guarded convention as B91D; A1F1/B2EC plain convention is
for non-colliding ranges). B949 needs no vec case (helper RTS, like A201).

## Regen recipe
1. lift.py b91a.snip OUT b6 entry_B91A,entry_B949 "" ADDRMAP PROV JMPTAB
VEC UNWIND off (and enforce for out_enf.c). Reference outputs here.
2. wp_b91a.py splices decls (vec block + full block), bodies (B91A before
B91D, B949 before B965), guarded case before B91D case, ADDRMAP (B91A
between B910/B91D, B949 between B935/B97A), PROV (entry_B91A between
B8EF/B91D, entry_B949 between B935/B97A), vec007A bank6 line (B91A between
B497 and B91D).
