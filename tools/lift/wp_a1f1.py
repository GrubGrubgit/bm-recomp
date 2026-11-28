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
MB=LIFT+"/manual_A1F1"
OB=bodies(open(MB+"/out_off.c").read(), ["b6_entry_A1F1"])
EB=bodies(open(MB+"/out_enf.c").read(), ["b6_entry_A1F1"])
PO=GEN+"/combined_off.c"
PE=GEN+"/combined_enf.c"
D1="static void b6_entry_A1B0(void);"+NL+"static void b6_entry_A1F4(void);"+NL
N1="static void b6_entry_A1B0(void);"+NL+"static void b6_entry_A1F1(void);"+NL+"static void b6_entry_A1F4(void);"+NL
D2="static void b6_entry_A1CC(void);"+NL+"static void b6_entry_A1F4(void);"+NL
N2="static void b6_entry_A1CC(void);"+NL+"static void b6_entry_A1F1(void);"+NL+"static void b6_entry_A1F4(void);"+NL
rep(PO, D1, N1)
rep(PE, D1, N1)
rep(PO, D2, N2)
rep(PE, D2, N2)
BB="static void __attribute__((used)) b6_entry_A1F4(void) {"
rep(PO, BB, OB+BB)
rep(PE, BB, EB+BB)
CB="case 0xA1F4: b6_entry_A1F4(); break;"+NL
CN="case 0xA1F1: b6_entry_A1F1(); break;"+NL+CB
rep(PO, CB, CN)
rep(PE, CB, CN)
rep(LIFT+"/ADDRMAP.txt", "A1EE 6 LA1EE"+NL+"A1F4 6 entry_A1F4"+NL, "A1EE 6 LA1EE"+NL+"A1F1 6 entry_A1F1"+NL+"A1F4 6 entry_A1F4"+NL)
rep(LIFT+"/PROV_ALL.txt", "entry_A1CC 6"+NL+"entry_A1F4 6"+NL, "entry_A1CC 6"+NL+"entry_A1F1 6"+NL+"entry_A1F4 6"+NL)
rep(LIFT+"/vec007A.txt", " A1B0 A1F4 A202", " A1B0 A1F1 A1F4 A202")
print("a1f1 splice ok")
