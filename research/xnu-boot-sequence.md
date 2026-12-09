# XNU Boot Sequence Research

**Project:** LacikaXD  
**Target:** Motorola Moto G60 (hanoip)  
**Status:** RESEARCH — NOT BOOTED  
**Research item:** 1.4 — XNU boot sequence

## Purpose

This document studies the high-level path from platform startup to XNU kernel initialization and Darwin userspace. It is an architecture study, not a boot or flashing guide.

## Important distinction

The device boot environment and the XNU kernel are separate. A platform-specific boot chain prepares the kernel and its boot information, then transfers control to the kernel entry point. The exact firmware, bootloader, image format, security checks, and handoff contract depend on the platform.

## Conceptual stages

1. **Platform startup:** processor execution begins through the device's platform-specific startup chain.
2. **Boot environment:** platform boot software performs its responsibilities and prepares the kernel image and boot information.
3. **Kernel entry:** control is transferred to XNU's architecture-specific entry code.
4. **Early ARM64 initialization:** XNU establishes early CPU state and uses the supplied boot arguments and platform information. Apple's ARM64 startup source includes the `_start` entry and the path into `start_first_cpu`; the ARM initialization routine documents entry from iBoot on Apple's platform.
5. **Kernel bootstrap:** XNU initializes core kernel facilities, including virtual memory, scheduling, machine/platform services, IPC, tasks and threads, and other startup subsystems.
6. **Later kernel startup:** additional facilities and device infrastructure are initialized; startup phases coordinate ordering.
7. **Userspace startup:** after the kernel has established the environment needed to run processes, userspace services and the wider Darwin system start. This is outside the kernel's own early entry sequence.

This is a conceptual map, not a universal exact ordering for every Apple device or XNU build.

## What the XNU source tells us

- `osfmk/arm64/start.s` contains ARM64 entry/startup code and early CPU setup.
- `osfmk/arm/arm_init.c` describes `arm_init` as running once on the boot CPU on entry from iBoot, and calls platform initialization.
- `osfmk/kern/startup.c` implements ordered startup phases through `kernel_startup_initialize_upto` and contains `kernel_bootstrap`.
- `doc/lifecycle/startup.md` explains that startup is organized into subsystems and ranks.

## Relevance to hanoip

ARM64 support alone does not establish that XNU can boot on the Moto G60. LacikaXD still needs evidence about the exact boot handoff contract, kernel image expectations, memory map, device-tree or equivalent platform description, interrupt controller, timer, SMP bring-up, storage, and platform-specific drivers. Apple's iBoot-specific handoff must not be assumed to match a Qualcomm/Motorola boot environment.

## Research conclusions

- XNU has architecture-specific early entry code and a staged kernel bootstrap.
- Platform initialization is a distinct concern from generic ARM64 CPU support.
- The kernel startup framework orders initialization work by subsystem and rank.
- Darwin userspace startup happens after the kernel is sufficiently initialized.
- No Moto G60 boot has been demonstrated by this research.

## Sources

- [Apple XNU startup lifecycle documentation](https://github.com/apple-oss-distributions/xnu/blob/main/doc/lifecycle/startup.md)
- [Apple XNU ARM64 startup assembly](https://github.com/apple-oss-distributions/xnu/blob/main/osfmk/arm64/start.s)
- [Apple XNU ARM initialization](https://github.com/apple-oss-distributions/xnu/blob/main/osfmk/arm/arm_init.c)
- [Apple XNU kernel startup implementation](https://github.com/apple-oss-distributions/xnu/blob/main/osfmk/kern/startup.c)
- [Apple XNU README](https://github.com/apple-oss-distributions/xnu/blob/main/README.md)
