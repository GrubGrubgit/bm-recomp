import os
BASE = "/data/data/com.termux/files/home/storage/AiAgent/def7cmrvqe"
LIFT = BASE + "/recomp/tools/lift"
GEN = BASE + "/recomp/gen"
NL = chr(10)

def rep(path, old, new, expect=1):
    s = open(path).read()
    c = s.count(old)
    assert c == expect, (path, old[:70], c)
    open(path, "w").write(s.replace(old, new))
    print("ok", os.path.basename(path), old[:56].replace(NL, "\\n"))

def bodies(src, want):
    parts = src.split("static void __attribute__((used)) ")
    got = {}
    for p in parts:
        nm = p.split("(void)")[0]
        if nm in want:
            cut = p.find(NL + "static void ")
            if cut >= 0:
                p = p[:cut] + NL
            got[nm] = "static void __attribute__((used)) " + p.rstrip() + NL
    assert set(got) == set(want), (set(got), set(want))
    blob = "".join([got[k] for k in want])
    assert "__builtin_trap" not in blob
    return blob

# ---- lift outputs ----
MB6 = LIFT + "/manual_VEC8"
B6OFF = open(MB6 + "/out_off_b6.c").read()
B6ENF = open(MB6 + "/out_enf_b6.c").read()
assert B6OFF == B6ENF, "b6 off/enf differ"
B4OFF = open(MB6 + "/out_off_b4.c").read()
B4ENF = open(MB6 + "/out_enf_b4.c").read()
assert B4OFF == B4ENF, "b4 off/enf differ"

RUNG = bodies(B6OFF, ["b6_entry_9C46", "b6_entry_9C4D", "b6_entry_9C54"])
assert "b6_entry_9C5B()" in RUNG
RUNG = RUNG.replace("b6_entry_9C5B();", "b6_L9C5B();")
assert "entry_9C5B" not in RUNG
T_B20C = bodies(B6OFF, ["b6_entry_B20C"])
T_AD08 = bodies(B6OFF, ["b6_entry_AD08"])
T_B6F4 = bodies(B6OFF, ["b6_entry_B6F4"])
P_B4E1 = bodies(B4OFF, ["b4_entry_B4E1", "b4_entry_B4ED"])
T_B560 = bodies(B4OFF, ["b4_entry_B560"])
T_B6A6 = bodies(B4OFF, ["b4_entry_B6A6"])
P_B70C = bodies(B4OFF, ["b4_entry_B70C", "b4_entry_B718"])
P_BBC2 = bodies(B4OFF, ["b4_entry_BBC2", "b4_entry_BBE2"])
B560_6A6 = T_B560 + T_B6A6

PO = GEN + "/combined_off.c"
PE = GEN + "/combined_enf.c"

# ---- decls: insert block before every occurrence of neighbor decl ----
DECLS = [
    ("b6_entry_9C49", ["b6_entry_9C46"]),
    ("b6_entry_9C50", ["b6_entry_9C4D"]),
    ("b6_entry_9C57", ["b6_entry_9C54"]),
    ("b6_entry_B20F", ["b6_entry_B20C"]),
    ("b6_entry_AD0B", ["b6_entry_AD08"]),
    ("b6_entry_B6F7", ["b6_entry_B6F4"]),
    ("b4_entry_B4E4", ["b4_entry_B4E1", "b4_entry_B4ED"]),
    ("b4_entry_B563", ["b4_entry_B560"]),
    ("b4_entry_B6A9", ["b4_entry_B6A6"]),
    ("b4_entry_B747", ["b4_entry_B70C", "b4_entry_B718"]),
    ("b4_entry_BC02", ["b4_entry_BBC2", "b4_entry_BBE2"]),
]
for path in (PO, PE):
    s = open(path).read()
    for neigh, news in DECLS:
        anchor = "static void " + neigh + "(void);" + NL
        c = s.count(anchor)
        assert c >= 1, (path, neigh, c)
        block = "".join("static void " + n + "(void);" + NL for n in news)
        s = s.replace(anchor, block + anchor)
        print("decl", os.path.basename(path), neigh, "x" + str(c))
    open(path, "w").write(s)

# ---- bodies ----
def add_body(path, blob, neigh_body):
    anchor = "static void __attribute__((used)) " + neigh_body + "(void) {"
    rep(path, anchor, blob + anchor)

# off: full locality
add_body(PO, RUNG, "b6_entry_9C49")
add_body(PO, T_B20C, "b6_entry_B20F")
add_body(PO, T_AD08, "b6_entry_AD0B")
add_body(PO, T_B6F4, "b6_entry_B6F7")
add_body(PO, P_B4E1, "b4_entry_B4E4")
add_body(PO, T_B560, "b4_entry_B563")
add_body(PO, T_B6A6, "b4_entry_B6A9")
add_body(PO, P_B70C, "b4_LB70C")
add_body(PO, P_BBC2, "b4_entry_BC02")
# enf: neighbors that exist in enf (9C49/9C50/9C57/B4E4/B563/LB70C bodies missing in enf)
add_body(PE, RUNG, "b6_entry_9C68")
add_body(PE, T_B20C, "b6_entry_B20F")
add_body(PE, T_AD08, "b6_entry_AD0B")
add_body(PE, T_B6F4, "b6_entry_B6F7")
add_body(PE, P_B4E1, "b4_entry_BBA9")
add_body(PE, B560_6A6, "b4_entry_B6A9")
add_body(PE, P_B70C, "b4_entry_B747")
add_body(PE, P_BBC2, "b4_entry_BC02")

# ---- vec cases ----
def add_case(path, newcase, neigh):
    lines = open(path).read().split(NL)
    idx = [i for i, l in enumerate(lines) if l.startswith("case 0x" + neigh + ":")]
    assert len(idx) == 1, (path, neigh, idx)
    lines.insert(idx[0], newcase)
    open(path, "w").write(NL.join(lines))
    print("case", os.path.basename(path), newcase[:46])

def G6(a, f):
    return "case 0x%s: if (swbank == prg[6]) b6_entry_%s(); else __builtin_trap(); break;" % (a, f)

def G4(a, f):
    return "case 0x%s: if (swbank == prg[4]) b4_entry_%s(); else __builtin_trap(); break;" % (a, f)

CASES = [
    ("9C46", G6("9C46", "9C46"), "9C49"),
    ("B20C", G6("B20C", "B20C"), "B20F"),
    ("AD08", G6("AD08", "AD08"), "AD0B"),
    ("B6F4", G6("B6F4", "B6F4"), "B6F7"),
    ("B4E1", G4("B4E1", "B4E1"), "B4E4"),
    ("B560", G4("B560", "B560"), "B563"),
    ("B6A6", G4("B6A6", "B6A6"), "B6A9"),
    ("BBC2", G4("BBC2", "BBC2"), "BCD9"),
]
for path in (PO, PE):
    for _tag, newcase, neigh in CASES:
        add_case(path, newcase, neigh)
# B70C: off repoints the wrong LB70C case; enf gains a new case
rep(PO, "b4_LB70C(); else", "b4_entry_B70C(); else")
add_case(PE, G4("B70C", "B70C"), "B70F")

# ---- ADDRMAP: sorted insertion ----
def add_addrmap(newentries):
    p = LIFT + "/ADDRMAP.txt"
    lines = open(p).read().split(NL)
    for addr, bank, name in sorted(newentries):
        nl = "%04X %d %s" % (addr, bank, name)
        assert nl not in lines, "dup " + nl
        idx = None
        for i, l in enumerate(lines):
            m = l.split()
            if len(m) == 3:
                try:
                    a = int(m[0], 16)
                except ValueError:
                    continue
                if a == addr and m[1] == str(bank):
                    raise AssertionError("dup addr+bank " + nl)
                if a > addr:
                    idx = i
                    break
        if idx is None:
            idx = len(lines) - 1 if lines and lines[-1] == "" else len(lines)
        lines.insert(idx, nl)
        print("addrmap", nl)
    open(p, "w").write(NL.join(lines))

add_addrmap([
    (0x9C46, 6, "entry_9C46"), (0x9C4D, 6, "entry_9C4D"), (0x9C54, 6, "entry_9C54"),
    (0xB20C, 6, "entry_B20C"), (0xAD08, 6, "entry_AD08"), (0xB6F4, 6, "entry_B6F4"),
    (0xB4E1, 4, "entry_B4E1"), (0xB4ED, 4, "entry_B4ED"), (0xB560, 4, "entry_B560"),
    (0xB6A6, 4, "entry_B6A6"), (0xB70C, 4, "entry_B70C"), (0xB718, 4, "entry_B718"),
    (0xBBC2, 4, "entry_BBC2"), (0xBBE2, 4, "entry_BBE2"),
])

# ---- PROV_ALL: sorted insertion within bank ----
def add_prov(newentries):
    p = LIFT + "/PROV_ALL.txt"
    lines = open(p).read().split(NL)
    def key(l):
        m = l.split()
        if len(m) != 2:
            return None
        nm, bk = m
        a = nm[6:] if nm.startswith("entry_") else (nm[1:] if nm.startswith("L") else None)
        try:
            return (int(bk), int(a, 16))
        except (ValueError, TypeError):
            return None
    for addr, bank, name in sorted(newentries, key=lambda t: (t[1], t[0])):
        nl = name + " " + str(bank)
        assert nl not in lines, "dup " + nl
        idx = None
        for i, l in enumerate(lines):
            k = key(l)
            if k and k[0] == bank and k[1] > addr:
                idx = i
                break
        assert idx is not None, ("no higher", nl)
        lines.insert(idx, nl)
        print("prov", nl)
    open(p, "w").write(NL.join(lines))

add_prov([
    (0x9C46, 6, "entry_9C46"), (0x9C4D, 6, "entry_9C4D"), (0x9C54, 6, "entry_9C54"),
    (0xB20C, 6, "entry_B20C"), (0xAD08, 6, "entry_AD08"), (0xB6F4, 6, "entry_B6F4"),
    (0xB4E1, 4, "entry_B4E1"), (0xB4ED, 4, "entry_B4ED"), (0xB560, 4, "entry_B560"),
    (0xB6A6, 4, "entry_B6A6"), (0xB70C, 4, "entry_B70C"), (0xB718, 4, "entry_B718"),
    (0xBBC2, 4, "entry_BBC2"), (0xBBE2, 4, "entry_BBE2"),
])

# ---- vec007A.txt: numeric insertion per bank line ----
def add_vec(bank, addrs):
    p = LIFT + "/vec007A.txt"
    lines = open(p).read().split(NL)
    for i, l in enumerate(lines):
        if l.startswith("007A %d " % bank):
            toks = l.split()
            head, vals = toks[:2], toks[2:]
            have = set(int(v, 16) for v in vals)
            for a in addrs:
                assert a not in have, ("dup vec", bank, "%04X" % a)
                have.add(a)
            newvals = " ".join("%04X" % v for v in sorted(have))
            lines[i] = head[0] + " " + head[1] + " " + newvals
            print("vec", bank, ["%04X" % a for a in addrs])
    open(p, "w").write(NL.join(lines))

add_vec(6, [0x9C46, 0xB20C, 0xAD08, 0xB6F4])
add_vec(4, [0xB4E1, 0xB560, 0xB6A6, 0xB70C, 0xBBC2])

# ---- PORT5.md ----
pp = LIFT + "/PORT5.md"
s = open(pp).read()
old30 = "wp_b94x.py (B94A/B94D)."
assert s.count(old30) == 1
s = s.replace(old30, old30 + " wp_vec8.py (9C46/B20C/AD08/B6F4/B4E1/B560/B6A6/B70C-repair/BBC2).")
s = s.rstrip(NL) + NL + NL + "## VEC8 (2026-11-29): 8 unmapped trap vectors + B70C repair" + NL
s += "9C46 (ladder rung NOPx3+LDA#06+BNE->L9C5B, type-50 direct path; byte-exact vs ROM), "
s += "B20C (jmp-B23F), AD08 (jmp-ADA9), B6F4 (jmp-B787), "
s += "B4E1 (jmp-B4ED RTS), B560 (jmp-B57D), B6A6 (jmp-B6AE RTS), "
s += "B70C repair (was fallthrough to B70F+return, now jmp-B718 RTS), "
s += "BBC2 (jmp-BBE2 RTS). 12 sibling primes already safe (auto-lifted bare RTS/JMP bodies, verified trap-free)." + NL
s += "Regen: lift.py manual_VEC8/b6.snip (entries 9C46,9C4D,9C54,9C5B-tail,B20C,AD08,B6F4; stubs B23F,ADA9,B787) + manual_VEC8/b4.snip (entries B4E1,B4ED,B560,B6A6,B70C,B718,BBC2,BBE2; stubs B57D,B6AE), UNWIND off+enforce (identical), wp_vec8.py splices decls/bodies/cases + ADDRMAP/PROV/vec007A." + NL
open(pp, "w").write(s)
print("PORT5 ok")
print("VEC8 splice ok")
