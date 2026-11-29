#include "runtime.h"
static void b6_entry_9C46(void);
static void b6_entry_9C4D(void);
static void b6_entry_9C54(void);
static void b6_entry_9C5B(void);
static void b6_entry_B20C(void);
static void b6_entry_AD08(void);
static void b6_entry_B6F4(void);
static void b6_entry_ADA9(void);
static void b6_entry_B23F(void);
static void b6_entry_B787(void);
static void b7_entry_D2B9(void);
static void __attribute__((used)) b6_entry_9C46(void) {
nmi_pc = 0x9C46;
nmi_poll("b6_entry_9C46");
;
cycles += 2;
nmi_pc = 0x9C47;
nmi_poll("b6_entry_9C46");
;
cycles += 2;
nmi_pc = 0x9C48;
nmi_poll("b6_entry_9C46");
;
cycles += 2;
nmi_pc = 0x9C49;
nmi_poll("b6_entry_9C46");
A = 0x06; setZN(A);
cycles += 2;
nmi_pc = 0x9C4B;
nmi_poll("b6_entry_9C46");
cycles += 2;
if ((!(P & 0x02))) { cycles += 1; b6_entry_9C5B(); return; }
nmi_pc = 0x9C4D;
nmi_poll("b6_entry_9C46");
b6_entry_9C4D();
return;
}
static void __attribute__((used)) b6_entry_9C4D(void) {
nmi_pc = 0x9C4D;
nmi_poll("b6_entry_9C4D");
;
cycles += 2;
nmi_pc = 0x9C4E;
nmi_poll("b6_entry_9C4D");
;
cycles += 2;
nmi_pc = 0x9C4F;
nmi_poll("b6_entry_9C4D");
;
cycles += 2;
nmi_pc = 0x9C50;
nmi_poll("b6_entry_9C4D");
A = 0x07; setZN(A);
cycles += 2;
nmi_pc = 0x9C52;
nmi_poll("b6_entry_9C4D");
cycles += 2;
if ((!(P & 0x02))) { cycles += 1; b6_entry_9C5B(); return; }
nmi_pc = 0x9C54;
nmi_poll("b6_entry_9C4D");
b6_entry_9C54();
return;
}
static void __attribute__((used)) b6_entry_9C54(void) {
nmi_pc = 0x9C54;
nmi_poll("b6_entry_9C54");
;
cycles += 2;
nmi_pc = 0x9C55;
nmi_poll("b6_entry_9C54");
;
cycles += 2;
nmi_pc = 0x9C56;
nmi_poll("b6_entry_9C54");
;
cycles += 2;
nmi_pc = 0x9C57;
nmi_poll("b6_entry_9C54");
A = 0x08; setZN(A);
cycles += 2;
nmi_pc = 0x9C59;
nmi_poll("b6_entry_9C54");
cycles += 2;
if ((!(P & 0x02))) { cycles += 1; b6_entry_9C5B(); return; }
nmi_pc = 0x9C5B;
nmi_poll("b6_entry_9C54");
b6_entry_9C5B();
return;
}
static void __attribute__((used)) b6_entry_9C5B(void) {
nmi_pc = 0x9C5B;
nmi_poll("b6_entry_9C5B");
WR(0x50, A);
cycles += 3;
nmi_pc = 0x9C5D;
nmi_poll("b6_entry_9C5B");
A = 0x35; setZN(A);
cycles += 2;
nmi_pc = 0x9C5F;
nmi_poll("b6_entry_9C5B");
WR(0x46, A);
cycles += 3;
nmi_pc = 0x9C61;
nmi_poll("b6_entry_9C5B");
A = 0xFF; setZN(A);
cycles += 2;
nmi_pc = 0x9C63;
nmi_poll("b6_entry_9C5B");
WR(0x51, A);
cycles += 3;
nmi_pc = 0x9C65;
nmi_poll("b6_entry_9C5B");
nmi_poll("b6_entry_9C5B");
cycles += 3;
b7_entry_D2B9(); return;
nmi_pc = 0x9C68;
nmi_poll("b6_entry_9C5B");
}
static void __attribute__((used)) b6_entry_B20C(void) {
nmi_pc = 0xB20C;
nmi_poll("b6_entry_B20C");
nmi_poll("b6_entry_B20C");
cycles += 3;
b6_entry_B23F(); return;
nmi_pc = 0xB20F;
nmi_poll("b6_entry_B20C");
}
static void __attribute__((used)) b6_entry_AD08(void) {
nmi_pc = 0xAD08;
nmi_poll("b6_entry_AD08");
nmi_poll("b6_entry_AD08");
cycles += 3;
b6_entry_ADA9(); return;
nmi_pc = 0xAD0B;
nmi_poll("b6_entry_AD08");
}
static void __attribute__((used)) b6_entry_B6F4(void) {
nmi_pc = 0xB6F4;
nmi_poll("b6_entry_B6F4");
nmi_poll("b6_entry_B6F4");
cycles += 3;
b6_entry_B787(); return;
nmi_pc = 0xB6F7;
nmi_poll("b6_entry_B6F4");
}
static void b6_entry_ADA9(void) { __builtin_trap(); }
static void b6_entry_B23F(void) { __builtin_trap(); }
static void b6_entry_B787(void) { __builtin_trap(); }
