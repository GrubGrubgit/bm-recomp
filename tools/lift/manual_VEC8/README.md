# Manual vec007A entries: VEC8 batch (8 unmapped trap vectors + B70C repair)

## Why manual
Device cross of behavior tables vs gen vec cases (2026-11-29) proved 12 of the
21 stock-mapped primes already safe (auto-lifted bare RTS/JMP bodies, trap-free
at every depth). The remaining 8 have NO vec case (default trap on dispatch):
bank6 9C46/B20C/AD08/B6F4, bank4 B4E1/B560/B6A6/BBC2. Plus bank4 B70C has a case
but points at a wrong fallthrough body (auto-lift mis-decoded the 4C JMP as
fallthrough to B70F+return: observably returns, wrong pc labels).

## ROM decode
- 9C46: EA EA EA A9 06 D0 0E = NOPx3, LDA imm 06, BNE 9C5B (ladder rung,
  NOP-start convention; byte-exact vs ROM; DUN[50] actor 0x32, type 32).
- B20C: JMP B23F (DUN[79] actor 0x4F, type 19).
- AD08: JMP ADA9 (DUN[111] actor 0x6F, type 12).
- B6F4: JMP B787 (DUN[137] actor 0x89, type 26).
- B4E1: JMP B4ED; B4ED is RTS (TANK[49] actor 0x31, type 5).
- B560: JMP B57D, exists (TANK[51] actor 0x33, type 6).
- B6A6: JMP B6AE, exists as RTS (TANK[56] actor 0x38, type 8).
- B70C: JMP B718; B718 is RTS (TANK[58] actor 0x3A, type 9).
- BBC2: JMP BBE2; BBE2 is RTS (TANK[71] actor 0x47, type 15).

## Cases
Guarded vec cases (Bxxx/Axxx collide across banks; 9Cxx guarded like the
ladder): 9C46/B20C/AD08/B6F4 prg6, B4E1/B560/B6A6/B70C/BBC2 prg4.
Helpers (no vec): 9C4D/9C54 (rung chain fallthroughs), B4ED/B718/BBE2 (RTS).

## Regen recipe
1. lift.py manual_VEC8/b6.snip with entries 9C46,9C4D,9C54,9C5B-tail,B20C,AD08,B6F4
   (stubs B23F,ADA9,B787) + b4.snip with entries B4E1,B4ED,B560,B6A6,B70C,B718,BBC2,BBE2
   (stubs B57D,B6AE), UNWIND off+enforce (identical, no JSR). 9C5B tail in snip
   (ladder shape); discarded at splice, rung calls repoint to b6_L9C5B.
2. wp_vec8.py splices decls/bodies/cases into gen combined off+enf, plus
   ADDRMAP/PROV_ALL/vec007A (numeric) + PORT5.md.
2b. fixdecl.py (run with cwd=recomp/gen): hoists BBC2/BBE2 decls (off) +
    B70C/B718/BBC2/BBE2 decls (enf) before the first b4_entry_B6A9 decl
    (C requires decl-before-first-use; wp_vec8 inserts at neighbor decls only).
3. gcc -fsyntax-only -Wall -Wextra both combined files: zero new warnings.
