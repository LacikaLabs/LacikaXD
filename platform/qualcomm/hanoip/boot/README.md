# Hanoip boot-information interface

This directory contains an initial LacikaXD-owned, host-testable description
of boot handoff metadata.

## What it does

- Defines a versioned ARM64 boot-information structure.
- Describes physical memory, the kernel image range, a device-tree address
  and length, and a bounded command-line field.
- Checks structure version and size, architecture, reserved fields, nonzero
  ranges, integer overflow, and whether the kernel range lies inside the
  described memory range.
- Performs metadata validation only. It never dereferences a physical address.

## Relationship to Apple XNU

The pinned XNU source defines its own ARM64 boot_args structure in
pexpert/pexpert/arm64/boot.h. That structure includes deviceTreeP,
deviceTreeLength, and CommandLine, among other fields. XNU's device-tree
API is declared in pexpert/pexpert/device_tree.h.

struct lacika_boot_info is deliberately not a binary copy of Apple's
boot_args, is not ABI-compatible with it, and is not passed to XNU. A future
loader integration must establish and document an explicit conversion or
handoff contract based on verified XNU entry requirements.

## Current limitations

- No bootloader or UEFI implementation consumes this structure.
- No physical memory map has been verified for the Moto G60.
- No device-tree blob has been captured or validated for this handoff.
- No XNU source files are modified or built by this component.
- Host tests prove only the metadata validator's behavior.

Do not use this interface to boot or modify a physical device.
