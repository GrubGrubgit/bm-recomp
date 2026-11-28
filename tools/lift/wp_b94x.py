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
def split2(blob, second):
    i=blob.find("static void __attribute__((used)) "+second)
    assert i>0, second
    return blob[:i], blob[i:]
MA=LIFT+"/manual_B94A"
OA=bodies(open(MA+"/out_off.c").read(), ["b6_entry_B94A", "b6_entry_B979"])
EA=bodies(open(MA+"/out_enf.c").read(), ["b6_entry_B94A", "b6_entry_B979"])
OB94A, OB979 = split2(OA, "b6_entry_B979")
EB94A, EB979 = split2(EA, "b6_entry_B979")
MD=LIFT+"/manual_B94D"
OD=bodies(open(MD+"/out_off.c").read(), ["b6_entry_B94D"])
ED=bodies(open(MD+"/out_enf.c").read(), ["b6_entry_B94D"])
PO=GEN+"/combined_off.c"
PE=GEN+"/combined_enf.c"
D1="static void b6_entry_B91A(void);"+NL+"static void b6_entry_B91D(void);"+NL+"static void b6_entry_B97A(void);"+NL
N1="static void b6_entry_B91A(void);"+NL+"static void b6_entry_B91D(void);"+NL+"static void b6_entry_B94A(void);"+NL+"static void b6_entry_B94D(void);"+NL+"static void b6_entry_B97A(void);"+NL
rep(PO, D1, N1)
rep(PE, D1, N1)
D2="static void b6_entry_B935(void);"+NL+"static void b6_entry_B949(void);"+NL+"static void b6_entry_B97A(void);"+NL
N2="static void b6_entry_B935(void);"+NL+"static void b6_entry_B949(void);"+NL+"static void b6_entry_B94A(void);"+NL+"static void b6_entry_B94D(void);"+NL+"static void b6_entry_B97A(void);"+NL
rep(PO, D2, N2)
rep(PE, D2, N2)
D3="static void b6_entry_B965(void);"+NL+"static void b6_entry_B9C0(void);"+NL
N3="static void b6_entry_B965(void);"+NL+"static void b6_entry_B979(void);"+NL+"static void b6_entry_B9C0(void);"+NL
rep(PO, D3, N3)
rep(PE, D3, N3)
BN="static void __attribute__((used)) b6_entry_B965(void) {"
rep(PO, BN, OB94A+OD+BN)
rep(PE, BN, EB94A+ED+BN)
BH="static void __attribute__((used)) b6_entry_B97A(void) {"
rep(PO, BH, OB979+BH)
rep(PE, BH, EB979+BH)
CB="case 0xB91D: if (swbank == prg[6]) b6_entry_B91D(); else __builtin_trap(); break;"+NL+"case 0xA8D5:"
CN="case 0xB91D: if (swbank == prg[6]) b6_entry_B91D(); else __builtin_trap(); break;"+NL+"case 0xB94A: if (swbank == prg[6]) b6_entry_B94A(); else __builtin_trap(); break;"+NL+"case 0xB94D: if (swbank == prg[6]) b6_entry_B94D(); else __builtin_trap(); break;"+NL+"case 0xA8D5:"
rep(PO, CB, CN)
rep(PE, CB, CN)
rep(LIFT+"/ADDRMAP.txt", "B949 6 entry_B949"+NL+"B97A 6 entry_B97A"+NL, "B949 6 entry_B949"+NL+"B94A 6 entry_B94A"+NL+"B94D 6 entry_B94D"+NL+"B97A 6 entry_B97A"+NL)
rep(LIFT+"/PROV_ALL.txt", "entry_B949 6"+NL+"entry_B97A 6"+NL, "entry_B949 6"+NL+"entry_B94A 6"+NL+"entry_B94D 6"+NL+"entry_B97A 6"+NL)
rep(LIFT+"/vec007A.txt", " B91D A8D5", " B91D B94A B94D A8D5")
print("b94x splice ok")
