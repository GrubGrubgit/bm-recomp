# Manual vec007A entries: VEC9 batch (3 true stock tank vectors)

## Why manual
Dispatch indexes slot_actor-1 (C9AE sbc #1, shared path): tank
behavior[i]=rom[i]=engine(i+1), so stock actors 51/56/58 use
rom[50/55/57] = B4EE/B65B/B6AF (actors 62/69 = B78F/BE61 pre-fixed in HEAD). All three had NO vec
case (default trap). Actors 39/42/49/71 (B931/BA47/B44F/BEF8) were
already safe (auto-lifted thunks, verified trap-free). VEC8 tank batch
(B4E1/B560/B6A6/B70C/BBC2 = rom[49/51/56/58/71]) serves actors
50/52/57/59/72 (editor-pack coverage); dungeon VEC8 unaffected
(behavior index = actor there: table +1 shift cancels the -1).

## ROM decode (bank4)
- B4EE: JMP B54F (actor 51, type 6). - B65B: JMP B680 (actor 56, type 8).
- B6AF: JMP B6E0 (actor 58, type 9). All targets pre-exist as entries.
B78F/BE61 (actors 62/69) were already fully fixed in HEAD, not touched.

## Cases
Guarded vec cases prg[4]: B4EE/B65B/B6AF. No helpers.

## Regen recipe
1. lift.py manual_VEC9/b4_9.snip with entries B4EE,B65B,B6AF
   (stubs B54F,B680,B6E0), UNWIND off+enforce (identical, no JSR).
2. wp_vec9.py splices decls/bodies/cases into gen combined off+enf, plus
   ADDRMAP/PROV_ALL/vec007A (numeric) + PORT5.md.
3. gcc -fsyntax-only -Wall -Wextra both combined files: zero new warnings.
