# Port5: vec007A bank6 area-5..8 actor-init vectors (warp traps, 2026-11-23)

## Why manual
The 0.2.47 tweaks menu added area warp (bm_warp). Warps to area idx 4,6,7
(game areas 5,7,8) trapped in vec007A default: first vectors B497/B91D/A8D5.
Headless warp matrix on production game.wasm reproduced all three.
Deeper soaks (warp + 4000f synthetic play) exposed 12 more in the same
family. All 15 were ByteTable gaps (da65 data) that are real game code on
the area-5+ actor-load path. The full all-bosses TAS (110003f, all 8 areas) replayed green on the PRE-lift engine (FULL-110003 closed 2026-11-22), so natural transitions never dispatch these vectors; the table is dispatch-observed and warp-only dispatches were invisible to it, so the
trace-driven vec007A table never observed them: coverage gap, not a
lifter bug. Only bm_warp entry (jams ram[0x14], musttails into C2FB, skips transition setup, stale actor slots) selects them.

## Vectors (all bank6, guarded swbank==prg[6] cases)
B494 (jmp B4A2 null), B497 (lda17 family), B91D (lda49/lsr/bcc fork),
B4A6 (long init, falls into B508), A8D5 (lda06 family), B97D (forked init,
falls into B9C0), BA03 (lda80 fork), B53D (forked init), B202 (lda13 leaf),
B58E (forked init, falls into B5FB), B57B (lda18 family), B575 (jmp F011),
B578 (jmp B58A null), B20F (forked init, falls into B23F), B253 (forked
init, falls into B26C), B97A (jmp-B9C0 trampoline), B4A3 (jmp-B508 trampoline), B58B (jmp-B5FB trampoline), B2EC (jmp-B308 trampoline, type-125 direct path; +3 twin B2EF pre-existing), A1F1 (jmp-A201 RTS trampoline, type-70 direct path; +3 twin A1F4 pre-existing), B91A (jmp-B949 RTS trampoline, type-140 direct path; +3 twin B91D pre-existing), B94A (jmp-B979 RTS trampoline, type-141 direct path) + B94D (init to B965, +3 twin of B94A; immediates A0/20 + 60/60 vs B91D A0/A0 + 60/E0, target B965 LDA-1D vs B935 LDA-1C). Fallthroughs transcribed as second entries (exact,
zero-cycle); same-bank external JMPs via stub slot; all JSR targets
pre-existing (xresolve verified, one each in ADDRMAP).

## Cases
Guarded bank6 cases appended after the B846/AC63 cluster in both
combined_off.c and combined_enf.c decl blocks (both), bodies (before the
fallthrough target body), switch, ADDRMAP, PROV_ALL, vec007A 6-line.
Splice scripts wp_port5.py (B494/B497/B91D/A8D5), wp_port5b.py
(B4A6/B97D), wp_port5c.py (BA03), wp_port5d.py + wp_port5d_fix.py
(B202/B53D; enf block2 lacks B3FE so its B202 decl went block1-only),
wp_port5e.py (B575/B578/B57B/B20F), wp_port5f.py (B58E/B253), wp_port5g.py (B97A), wp_port5h.py (B4A3), wp_port5i.py (B58B), wp_b2ec.py (B2EC), wp_a1f1.py (A1F1), wp_b91a.py (B91A), wp_b94x.py (B94A/B94D). wp_vec8.py (9C46/B20C/AD08/B6F4/B4E1/B560/B6A6/B70C-repair/BBC2). wp_vec9.py (B4EE/B65B/B6AF).

## Verify
gcc -fsyntax-only -Wall -Wextra: off zero warnings; enf warnings are
pre-existing (97 lines on HEAD too, none on the new functions).
Warp matrix 8/8 clean (1700f each), gameplay soaks 4x4000f + 4x15000f
(right/left/up/down/pause cycling) clean, full TAS movie-area13 (areas 1-3) replay
120568f trap-free on the final engine (proves no area 1-3 regression).
The all-bosses TAS (all 8 areas, natural entry) is green with and without these lifts, so it cannot observe warp-only vectors; for warp entry, soaks are the coverage. More ByteTable
gap vectors may exist deeper in areas 5-8 (same whack-a-mole applies).

## VEC8 (2026-11-29): 8 unmapped trap vectors + B70C repair
9C46 (ladder rung NOPx3+LDA#06+BNE->L9C5B, type-50 direct path; byte-exact vs ROM), B20C (jmp-B23F), AD08 (jmp-ADA9), B6F4 (jmp-B787), B4E1 (jmp-B4ED RTS), B560 (jmp-B57D), B6A6 (jmp-B6AE RTS), B70C repair (was fallthrough to B70F+return, now jmp-B718 RTS), BBC2 (jmp-BBE2 RTS). 12 sibling primes already safe (auto-lifted bare RTS/JMP bodies, verified trap-free).
Regen: lift.py manual_VEC8/b6.snip (entries 9C46,9C4D,9C54,9C5B-tail,B20C,AD08,B6F4; stubs B23F,ADA9,B787) + manual_VEC8/b4.snip (entries B4E1,B4ED,B560,B6A6,B70C,B718,BBC2,BBE2; stubs B57D,B6AE), UNWIND off+enforce (identical), wp_vec8.py splices decls/bodies/cases + ADDRMAP/PROV/vec007A.

## VEC9 (2026-11-29): 3 true stock tank vectors (actor-1 correction)
Dispatch indexes slot_actor-1 (C9AE sbc #1): tank behavior[i]=rom[i]=engine(i+1), so stock actors 51/56/58 use rom[50/55/57]. B4EE (jmp-B54F), B65B (jmp-B680), B6AF (jmp-B6E0); B78F/BE61 (actors 62/69) were already fully fixed in HEAD, not touched. all targets pre-exist as entries. Dungeon half of VEC8 unaffected (behavior index=actor there: +1 table shift cancels the -1).
Regen: lift.py manual_VEC9/b4_9.snip (entries B4EE,B65B,B6AF; stubs B54F,B680,B6E0), UNWIND off+enforce (identical), wp_vec9.py.
