#include "runtime.h"
static void b4_entry_B4EE(void);
static void b4_entry_B65B(void);
static void b4_entry_B6AF(void);
static void b4_entry_B78F(void);
static void b4_entry_BE61(void);
static void b4_entry_B54F(void);
static void b4_entry_B680(void);
static void b4_entry_B6E0(void);
static void b4_entry_B7BD(void);
static void b4_entry_BE95(void);
static void __attribute__((used)) b4_entry_B4EE(void) {
nmi_pc = 0xB4EE;
nmi_poll("b4_entry_B4EE");
nmi_poll("b4_entry_B4EE");
cycles += 3;
b4_entry_B54F(); return;
nmi_pc = 0xB4F1;
nmi_poll("b4_entry_B4EE");
}
static void __attribute__((used)) b4_entry_B65B(void) {
nmi_pc = 0xB65B;
nmi_poll("b4_entry_B65B");
nmi_poll("b4_entry_B65B");
cycles += 3;
b4_entry_B680(); return;
nmi_pc = 0xB65E;
nmi_poll("b4_entry_B65B");
}
static void __attribute__((used)) b4_entry_B6AF(void) {
nmi_pc = 0xB6AF;
nmi_poll("b4_entry_B6AF");
nmi_poll("b4_entry_B6AF");
cycles += 3;
b4_entry_B6E0(); return;
nmi_pc = 0xB6B2;
nmi_poll("b4_entry_B6AF");
}
static void __attribute__((used)) b4_entry_B78F(void) {
nmi_pc = 0xB78F;
nmi_poll("b4_entry_B78F");
nmi_poll("b4_entry_B78F");
cycles += 3;
b4_entry_B7BD(); return;
nmi_pc = 0xB792;
nmi_poll("b4_entry_B78F");
}
static void __attribute__((used)) b4_entry_BE61(void) {
nmi_pc = 0xBE61;
nmi_poll("b4_entry_BE61");
nmi_poll("b4_entry_BE61");
cycles += 3;
b4_entry_BE95(); return;
nmi_pc = 0xBE64;
nmi_poll("b4_entry_BE61");
}
static void b4_entry_B54F(void) { __builtin_trap(); }
static void b4_entry_B680(void) { __builtin_trap(); }
static void b4_entry_B6E0(void) { __builtin_trap(); }
static void b4_entry_B7BD(void) { __builtin_trap(); }
static void b4_entry_BE95(void) { __builtin_trap(); }
