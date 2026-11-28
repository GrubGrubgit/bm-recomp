#include "runtime.h"
static void b6_entry_B91A(void);
static void b6_entry_B949(void);
static void __attribute__((used)) b6_entry_B91A(void) {
nmi_pc = 0xB91A;
nmi_poll("b6_entry_B91A");
nmi_poll("b6_entry_B91A");
cycles += 3;
b6_entry_B949(); return;
nmi_pc = 0xB91D;
nmi_poll("b6_entry_B91A");
}
static void __attribute__((used)) b6_entry_B949(void) {
nmi_pc = 0xB949;
nmi_poll("b6_entry_B949");
cycles += 6;
return;
nmi_pc = 0xB94A;
nmi_poll("b6_entry_B949");
}
