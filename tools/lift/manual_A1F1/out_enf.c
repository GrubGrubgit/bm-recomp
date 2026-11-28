#include "runtime.h"
static void b6_entry_A1F1(void);
static void b6_entry_A201(void);
static void __attribute__((used)) b6_entry_A1F1(void) {
nmi_pc = 0xA1F1;
nmi_poll("b6_entry_A1F1");
nmi_poll("b6_entry_A1F1");
cycles += 3;
b6_entry_A201(); return;
nmi_pc = 0xA1F4;
nmi_poll("b6_entry_A1F1");
}
static void b6_entry_A201(void) { __builtin_trap(); }

