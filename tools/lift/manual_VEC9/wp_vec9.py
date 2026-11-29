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

MB9 = LIFT + "/manual_VEC9"
OFF = open(MB9 + "/out_off.c").read()
ENF = open(MB9 + "/out_enf.c").read()
assert OFF == ENF, "off/enf differ"
T_B4EE = bodies(OFF, ["b4_entry_B4EE"])
T_B65B = bodies(OFF, ["b4_entry_B65B"])
T_B6AF = bodies(OFF, ["b4_entry_B6AF"])

PO = GEN + "/combined_off.c"
PE = GEN + "/combined_enf.c"

DECLS = [
    ("b4_entry_B4F1", ["b4_entry_B4EE"]),
    ("b4_entry_B65E", ["b4_entry_B65B"]),
    ("b4_entry_B6B2", ["b4_entry_B6AF"]),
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

def add_body(path, blob, neigh_body):
    anchor = "static void __attribute__((used)) " + neigh_body + "(void) {"
    rep(path, anchor, blob + anchor)

add_body(PO, T_B4EE, "b4_entry_B4F1")
add_body(PO, T_B65B, "b4_entry_B65E")
add_body(PO, T_B6AF, "b4_entry_B6B2")
add_body(PE, T_B4EE, "b4_entry_BBA9")
add_body(PE, T_B65B, "b4_entry_B6B2")
add_body(PE, T_B6AF, "b4_entry_B6B2")

def add_case(path, newcase, neigh):
    lines = open(path).read().split(NL)
    idx = [i for i, l in enumerate(lines) if l.startswith("case 0x" + neigh + ":")]
    assert len(idx) == 1, (path, neigh, idx)
    lines.insert(idx[0], newcase)
    open(path, "w").write(NL.join(lines))
    print("case", os.path.basename(path), newcase[:46])

def G4(a, f):
    return "case 0x%s: if (swbank == prg[4]) b4_entry_%s(); else __builtin_trap(); break;" % (a, f)

add_case(PO, G4("B4EE", "B4EE"), "B4F1")
add_case(PO, G4("B65B", "B65B"), "B65E")
add_case(PO, G4("B6AF", "B6AF"), "B6B2")
add_case(PE, G4("B4EE", "B4EE"), "B4F1")
add_case(PE, G4("B65B", "B65B"), "B65E")
add_case(PE, G4("B6AF", "B6AF"), "B6B2")

def add_addrmap(newentries):
    p = LIFT + "/ADDRMAP.txt"
    lines = open(p).read().split(NL)
    for addr, bank, name in sorted(newentries):
        nl = "%04X %d %s" % (addr, bank, name)
        if nl in lines:
            print("addrmap have", nl)
            continue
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
    (0xB4EE, 4, "entry_B4EE"), (0xB65B, 4, "entry_B65B"), (0xB6AF, 4, "entry_B6AF"),
])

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
        if nl in lines:
            print("prov have", nl)
            continue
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
    (0xB4EE, 4, "entry_B4EE"), (0xB65B, 4, "entry_B65B"), (0xB6AF, 4, "entry_B6AF"),
])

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

add_vec(4, [0xB4EE, 0xB65B, 0xB6AF])

pp = LIFT + "/PORT5.md"
s = open(pp).read()
tag = "wp_vec8.py (9C46/B20C/AD08/B6F4/B4E1/B560/B6A6/B70C-repair/BBC2)."
assert s.count(tag) == 1
s = s.replace(tag, tag + " wp_vec9.py (B4EE/B65B/B6AF).")
s = s.rstrip(NL) + NL + NL + "## VEC9 (2026-11-29): 3 true stock tank vectors (actor-1 correction)" + NL
s += "Dispatch indexes slot_actor-1 (C9AE sbc #1): tank behavior[i]=rom[i]=engine(i+1), "
s += "so stock actors 51/56/58 use rom[50/55/57]. "
s += "B4EE (jmp-B54F), B65B (jmp-B680), B6AF (jmp-B6E0); "
s += "B78F/BE61 (actors 62/69) were already fully fixed in HEAD, not touched. "
s += "all targets pre-exist as entries. Dungeon half of VEC8 unaffected (behavior index=actor there: +1 table shift cancels the -1)." + NL
s += "Regen: lift.py manual_VEC9/b4_9.snip (entries B4EE,B65B,B6AF; stubs B54F,B680,B6E0), UNWIND off+enforce (identical), wp_vec9.py." + NL
open(pp, "w").write(s)
print("PORT5 ok")
print("VEC9 splice ok")
