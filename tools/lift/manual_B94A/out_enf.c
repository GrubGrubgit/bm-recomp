#include "runtime.h"
static void b6_entry_B94A(void);
static void b6_entry_B979(void);
static void __attribute__((used)) b6_entry_B94A(void) {
nmi_pc = 0xB94A;
nmi_poll("b6_entry_B94A");
nmi_poll("b6_entry_B94A");
cycles += 3;
b6_entry_B979(); return;
nmi_pc = 0xB94D;
nmi_poll("b6_entry_B94A");
}
static void __attribute__((used)) b6_entry_B979(void) {
nmi_pc = 0xB979;
nmi_poll("b6_entry_B979");
cycles += 6;
return;
nmi_pc = 0xB97A;
nmi_poll("b6_entry_B979");
}
