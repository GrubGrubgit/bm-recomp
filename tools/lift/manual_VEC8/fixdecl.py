import os
NL=chr(10)
def insert_first(path, neighbor, news):
    s=open(path).read()
    anchor="static void "+neighbor+"(void);"+NL
    i=s.find(anchor)
    assert i>=0,(path,neighbor)
    block="".join("static void "+n+"(void);"+NL for n in news)
    s=s[:i]+block+s[i:]
    open(path,"w").write(s)
    print("fixed",os.path.basename(path),neighbor,"line",s[:i].count(NL)+1)
insert_first("combined_off.c","b4_entry_B6A9",["b4_entry_BBC2","b4_entry_BBE2"])
insert_first("combined_enf.c","b4_entry_B6A9",["b4_entry_B70C","b4_entry_B718","b4_entry_BBC2","b4_entry_BBE2"])
