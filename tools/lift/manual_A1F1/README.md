# Manual vec007A entry: bank6 A1F1 (type-70 direct-path thunk to A201)

## Why manual
Port trapped vec007A-unmapped v=A1F1 swbank=6 at user movie frame 6774
(area 8 dungeon L1, slot 6/8 actor type 70 = 0x46). Bank6 behavior table
word[70] at $8002+2*69 holds A1F1; LC9AE $15-path adds +3 only when
$15==0, here the direct vector A1F1 was computed. A1F1 was never observed
by edge/St tracers (only the +3 twin A1F4 was), so vec007A.txt had no
case and the lift never seeded it. Same coverage-gap family as
B2EC (type-125 direct path to B308) and B4A3/B58B (bank6 trampolines).

## ROM decode (bank6, 3 bytes A1F1-A1F3; disasm marked ByteTable)
A1F1: 4C 01 A2 = JMP $A201 (direct-path thunk; +3 twin A1F4 is the init
path and is already lifted as b6_entry_A1F4).
A201 body already exists in the build (b6_entry_A201: RTS, reached via
fallthrough from A1FC), so the A1F1 body is just the thunk. Off/enf
identical (no JSR, no unwind wraps), matching the B2EC trampoline shape
byte for byte (double nmi_poll, cycles += 3, call + return, dead
fallthrough tail).

## Hardware legitimacy
JMP $A201 is unconditional ROM code on the taken path: the game computed
A1F1 from its own behavior table (type 70 verified in ROM table at
bank6+2: word[70]=A1F1) with the actor live in slots 6/8. Mesen executes
the same bytes. User movie bmbug-f6774 replays the trap headless
(enhanced+saves on, matching the user log) before the fix.

## Cases
vec007A bank6 plain case for A1F1 (bank6-only address, no bank4
collision, same guarded/plain convention as A1F4).

## Regen recipe
1. lift.py a1f1.snip OUT b6 entry_A1F1 entry_A201 ADDRMAP PROV JMPTAB
UNWIND off (and enforce for out_enf.c). Reference outputs here.
2. wp_a1f1.py splices decls (both decl blocks, sorted), body (before
A1F4 body), case (between A1B0 and A1F4 cases) into gen combined off/enf;
ADDRMAP (A1F1 between A1EE and A1F4); PROV_ALL (entry_A1F1 between
entry_A1CC and entry_A1F4); vec007A bank6 line (A1F1 between A1B0
and A1F4).
