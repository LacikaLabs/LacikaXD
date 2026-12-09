# PEXPERT and Board Support Research

**Project:** LacikaXD  
**Target:** Motorola Moto G60 (hanoip)  
**Status:** RESEARCH — NOT BOOTED  
**Research item:** 1.5 — Platform Expert and board support

## Purpose

Investigate how XNU separates generic kernel mechanisms from platform-specific hardware support. This is source-code research only; it does not establish that the Moto G60 is supported by XNU.

## What PEXPERT does

PEXPERT (Platform Expert) is XNU's platform-specific support layer. Its interfaces cover platform initialization, boot arguments, CPU operations, interrupt-handler installation, console support, and machine/platform information.

Examples of documented interfaces include:

- `PE_init_platform` — initialize platform-specific state.
- `PE_boot_args` and boot-argument parsing interfaces — access boot-provided configuration.
- `PE_cpu_start` — platform CPU-start support.
- `PE_install_interrupt_handler` — install an interrupt handler.
- `PEGetMachineName` and `PEGetModelName` — retrieve platform identity information.

## Board configuration

The ARM64 board configuration headers describe SoC- or board-family-specific properties used when compiling and configuring XNU. Apple's `pexpert/pexpert/arm64/board_config.h` documents a general grouping of CPU type, CPU configuration, feature disables/workarounds, CPU topology, and other platform configuration. It contains configurations for particular Apple platforms and a virtual Apple platform.

This is not a generic database that automatically supports every ARM64 SoC. A Snapdragon-based phone cannot be assumed compatible just because XNU has ARM64 code or because a different ARM64 board configuration exists.

## Platform initialization and boot information

Apple's ARM initialization code calls `PE_init_platform(FALSE, args)` during early boot. The ARM PEXPERT implementation uses boot arguments and platform data, including device-tree information, to establish platform state. The source also has a later initialization stage after virtual memory is initialized. Exact details differ by XNU version and Apple platform.

A device tree or equivalent platform description can convey information about hardware resources and topology. It does not replace the implementation needed to operate those devices.

## Relevance to Moto G60 (hanoip)

LacikaXD needs verified knowledge of the phone's platform description and hardware interfaces before estimating what PEXPERT work would be required. Important research areas include:

- exact SoC identity and CPU topology;
- physical memory layout and reserved regions;
- interrupt controller and interrupt routing;
- architectural and platform timers;
- secondary CPU startup and coordination;
- device-tree conventions and boot handoff data;
- console and early diagnostic support;
- platform-specific power and device initialization dependencies.

These are research questions, not instructions to alter the phone's boot chain. Existing Android/Linux device support is evidence about the hardware, but it does not prove that XNU can use the same descriptions or drivers unchanged.

## Findings

1. PEXPERT is the platform-specific layer of XNU.
2. XNU exposes platform APIs for initialization, CPU operations, interrupts, console and machine information.
3. ARM64 board configuration captures SoC/board-specific CPU and platform properties.
4. Apple's board configurations are platform-specific; they do not imply generic Qualcomm support.
5. The Moto G60's required PEXPERT implementation and compatibility remain unverified.
6. LacikaXD remains RESEARCH — NOT BOOTED.

## Sources

- [Apple Platform Expert documentation](https://developer.apple.com/documentation/kernel/driver_support/platform_expert)
- [Apple XNU ARM64 board_config.h](https://github.com/apple-oss-distributions/xnu/blob/main/pexpert/pexpert/arm64/board_config.h)
- [Apple XNU ARM platform initialization](https://github.com/apple-oss-distributions/xnu/blob/main/pexpert/arm/pe_init.c)
- [Apple XNU ARM initialization](https://github.com/apple-oss-distributions/xnu/blob/main/osfmk/arm/arm_init.c)
- [Apple XNU README](https://github.com/apple-oss-distributions/xnu/blob/main/README.md)
