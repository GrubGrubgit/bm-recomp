#include "runtime.h"
static void b4_entry_B4E1(void);
static void b4_entry_B4ED(void);
static void b4_entry_B560(void);
static void b4_entry_B6A6(void);
static void b4_entry_B70C(void);
static void b4_entry_B718(void);
static void b4_entry_BBC2(void);
static void b4_entry_BBE2(void);
static void b4_entry_B57D(void);
static void b4_entry_B6AE(void);
static void __attribute__((used)) b4_entry_B4E1(void) {
nmi_pc = 0xB4E1;
nmi_poll("b4_entry_B4E1");
nmi_poll("b4_entry_B4E1");
cycles += 3;
b4_entry_B4ED(); return;
nmi_pc = 0xB4E4;
nmi_poll("b4_entry_B4E1");
}
static void __attribute__((used)) b4_entry_B4ED(void) {
nmi_pc = 0xB4ED;
nmi_poll("b4_entry_B4ED");
cycles += 6;
return;
nmi_pc = 0xB4EE;
nmi_poll("b4_entry_B4ED");
}
static void __attribute__((used)) b4_entry_B560(void) {
nmi_pc = 0xB560;
nmi_poll("b4_entry_B560");
nmi_poll("b4_entry_B560");
cycles += 3;
b4_entry_B57D(); return;
nmi_pc = 0xB563;
nmi_poll("b4_entry_B560");
}
static void __attribute__((used)) b4_entry_B6A6(void) {
nmi_pc = 0xB6A6;
nmi_poll("b4_entry_B6A6");
nmi_poll("b4_entry_B6A6");
cycles += 3;
b4_entry_B6AE(); return;
nmi_pc = 0xB6A9;
nmi_poll("b4_entry_B6A6");
}
static void __attribute__((used)) b4_entry_B70C(void) {
nmi_pc = 0xB70C;
nmi_poll("b4_entry_B70C");
nmi_poll("b4_entry_B70C");
cycles += 3;
b4_entry_B718(); return;
nmi_pc = 0xB70F;
nmi_poll("b4_entry_B70C");
}
static void __attribute__((used)) b4_entry_B718(void) {
nmi_pc = 0xB718;
nmi_poll("b4_entry_B718");
cycles += 6;
return;
nmi_pc = 0xB719;
nmi_poll("b4_entry_B718");
}
static void __attribute__((used)) b4_entry_BBC2(void) {
nmi_pc = 0xBBC2;
nmi_poll("b4_entry_BBC2");
nmi_poll("b4_entry_BBC2");
cycles += 3;
b4_entry_BBE2(); return;
nmi_pc = 0xBBC5;
nmi_poll("b4_entry_BBC2");
}
static void __attribute__((used)) b4_entry_BBE2(void) {
nmi_pc = 0xBBE2;
nmi_poll("b4_entry_BBE2");
cycles += 6;
return;
nmi_pc = 0xBBE3;
nmi_poll("b4_entry_BBE2");
}
static void b4_entry_B57D(void) { __builtin_trap(); }
static void b4_entry_B6AE(void) { __builtin_trap(); }
