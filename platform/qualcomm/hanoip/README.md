# Qualcomm hanoip platform layer

This directory contains the first original C platform-layer component for
LacikaXD's Motorola Moto G60 (hanoip) research target.

## Files

- platform.h — public descriptor types and accessor/validation declarations.
- platform.c — immutable target descriptor and metadata validation.

## Current implementation

The descriptor records the selected target identity:

- Motorola Moto G60
- Device codename: hanoip
- Qualcomm SM7150-AC
- ARM64
- Adreno 618

The descriptor deliberately reports LACIKA_PLATFORM_STATE_RESEARCH.
It contains no physical addresses, register definitions, interrupt-controller
implementation, timer implementation, memory map, or boot protocol.

## Build and test

From the repository root:

```sh
make platform-test
```

The test is compiled with the host C compiler and runs as a normal userspace
program. It validates descriptor metadata only.

## Integration boundary

This component is an original, standalone C foundation. It is **not yet
included in Apple's XNU build**, does not implement a XNU Platform Expert, and
does not establish that the Moto G60 can boot XNU.

Future hardware-facing work must be based on verified hanoip device-tree,
SoC documentation, and XNU interface analysis. Do not add guessed MMIO
addresses, interrupt numbers, timer registers, or boot assumptions.

Original LacikaXD code in this directory is licensed under Apache-2.0.
