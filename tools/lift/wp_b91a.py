import os
BASE="/data/data/com.termux/files/home/storage/AiAgent/def7cmrvqe"
LIFT=BASE+"/recomp/tools/lift"
GEN=BASE+"/recomp/gen"
NL=chr(10)
def rep(path, old, new, expect=1):
    s=open(path).read()
    c=s.count(old)
    assert c==expect, (path, old[:70], c)
    open(path,"w").write(s.replace(old,new))
    print("ok", os.path.basename(path), old[:50])
def bodies(src, want):
    parts=src.split("static void __attribute__((used)) ")
    got={}
    for p in parts:
        nm=p.split("(void)")[0]
        if nm in want:
            cut=p.find(NL+"static void ")
            if cut>=0:
                p=p[:cut]+NL
            got[nm]="static void __attribute__((used)) "+p.rstrip()+NL
    assert set(got)==set(want), (set(got), set(want))
    blob="".join([got[k] for k in want])
    assert "__builtin_trap" not in blob
    return blob
MB=LIFT+"/manual_B91A"
OB=bodies(open(MB+"/out_off.c").read(), ["b6_entry_B91A", "b6_entry_B949"])
EB=bodies(open(MB+"/out_enf.c").read(), ["b6_entry_B91A", "b6_entry_B949"])
# split thunk vs helper (OB contains both in lift order B91A,B949)
# bodies() preserves want order, so OB = B91A+B949; split by marker
def split2(blob):
    i=blob.find("static void __attribute__((used)) b6_entry_B949")
    assert i>0
    return blob[:i], blob[i:]
OB91A, OB949 = split2(OB)
EB91A, EB949 = split2(EB)
PO=GEN+"/combined_off.c"
PE=GEN+"/combined_enf.c"
# decl block 1 (vec-only, top): B846,B91D,B97A -> insert B91A between B846/B91D
D1="static void b6_entry_B846(void);"+NL+"static void b6_entry_B91D(void);"+NL+"static void b6_entry_B97A(void);"+NL
N1="static void b6_entry_B846(void);"+NL+"static void b6_entry_B91A(void);"+NL+"static void b6_entry_B91D(void);"+NL+"static void b6_entry_B97A(void);"+NL
rep(PO, D1, N1)
rep(PE, D1, N1)
# decl block 2 (full): B846,B91D,B859 -> insert B91A
D2="static void b6_entry_B846(void);"+NL+"static void b6_entry_B91D(void);"+NL+"static void b6_entry_B859(void);"+NL
N2="static void b6_entry_B846(void);"+NL+"static void b6_entry_B91A(void);"+NL+"static void b6_entry_B91D(void);"+NL+"static void b6_entry_B859(void);"+NL
rep(PO, D2, N2)
rep(PE, D2, N2)
# decl block 2 helper: B935,B97A -> insert B949
D3="static void b6_entry_B935(void);"+NL+"static void b6_entry_B97A(void);"+NL
N3="static void b6_entry_B935(void);"+NL+"static void b6_entry_B949(void);"+NL+"static void b6_entry_B97A(void);"+NL
rep(PO, D3, N3)
rep(PE, D3, N3)
# bodies: B91A before B91D
BB="static void __attribute__((used)) b6_entry_B91D(void) {"
rep(PO, BB, OB91A+BB)
rep(PE, BB, EB91A+BB)
# bodies: B949 before B965
BN="static void __attribute__((used)) b6_entry_B965(void) {"
rep(PO, BN, OB949+BN)
rep(PE, BN, EB949+BN)
# vec case (guarded, like B91D neighbor)
CB="case 0xB91D: if (swbank == prg[6]) b6_entry_B91D(); else __builtin_trap(); break;"+NL
CN="case 0xB91A: if (swbank == prg[6]) b6_entry_B91A(); else __builtin_trap(); break;"+NL+CB
rep(PO, CB, CN)
rep(PE, CB, CN)
rep(LIFT+"/ADDRMAP.txt", "B910 6 LB910"+NL+"B91D 6 entry_B91D"+NL, "B910 6 LB910"+NL+"B91A 6 entry_B91A"+NL+"B91D 6 entry_B91D"+NL)
rep(LIFT+"/ADDRMAP.txt", "B935 6 entry_B935"+NL+"B97A 6 entry_B97A"+NL, "B935 6 entry_B935"+NL+"B949 6 entry_B949"+NL+"B97A 6 entry_B97A"+NL)
rep(LIFT+"/PROV_ALL.txt", "entry_B8EF 6"+NL+"entry_B91D 6"+NL, "entry_B8EF 6"+NL+"entry_B91A 6"+NL+"entry_B91D 6"+NL)
rep(LIFT+"/PROV_ALL.txt", "entry_B935 6"+NL+"entry_B97A 6"+NL, "entry_B935 6"+NL+"entry_B949 6"+NL+"entry_B97A 6"+NL)
rep(LIFT+"/vec007A.txt", " B497 B91D A8D5", " B497 B91A B91D A8D5")
print("b91a splice ok")
