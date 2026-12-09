# XNU 12377.121.6 Source and Build Audit

**Project:** LacikaXD  
**Target device:** Motorola Moto G60 (`hanoip`)  
**Research baseline:** iOS 26.5 / Darwin 25.5 family  
**Public XNU tag:** `xnu-12377.121.6`  
**Verified source commit:** `ac9718fb1af618d5ce8678d0dc6e8a58f252216f`  
**Status:** Source inspected; no kernel build attempted; device not booted.

## 1. Source provenance

The source was cloned from Apple's public repository:

- Repository: https://github.com/apple-oss-distributions/xnu
- Tag: `xnu-12377.121.6`
- Commit: `ac9718fb1af618d5ce8678d0dc6e8a58f252216f`

The checkout reports `git describe --tags --exact-match` as `xnu-12377.121.6`. The working tree reports `HEAD (no branch)`, which is expected when checking out a tag in detached-HEAD mode. It is not evidence of a failed clone.

This public tag is a research baseline in the Darwin 25.5 / iOS 26.5 family. It must not be described as proof that it is the exact kernel source/build used by every iOS 26.5 device build. The project must retain the exact tag and commit above when referring to this source snapshot.

## 2. Source tree confirmed

The inspected checkout contains these directories:

| Directory | Upstream description / role |
|---|---|
| `osfmk/` | Mach kernel subsystems |
| `bsd/` | BSD subsystems |
| `iokit/` | IOKit driver framework |
| `pexpert/` | Platform-specific support |
| `libkern/` | Kernel libraries and IOKit support |
| `libsa/` | Kernel bootstrap support |
| `makedefs/` | Top-level build rules and definitions |

Other directories in the upstream README include `config/`, `SETUP/`, `EXTERNAL_HEADERS/`, `libsyscall/`, `libkdd/`, `security/`, and `tools/`.

## 3. External build requirements stated by upstream README

The inspected README's external-developer instructions identify:

- Xcode aligned with the target macOS release.
- A macOS SDK selected through Xcode tooling (`xcrun`).
- Kernel Debug Kit (KDK) for the documented Apple-silicon build setup.
- Version-matched dependencies including AvailabilityVersions, libdispatch, and XNU headers.
- DTrace CTF tools are described as optional.
- Build steps use Apple tooling such as `xcodebuild`, `xcrun`, and `ditto`.

The README describes the external Apple-silicon example using `SDKROOT=macosx`, `KDKROOT`, and `TARGET_CONFIGS`, with an Apple platform identifier such as `T8101`. Its example is for an Apple Mac platform. It is not a recipe for a Qualcomm Snapdragon phone.

The upstream README also documents kernel configuration names such as `DEVELOPMENT`, `DEBUG`, `RELEASE`, and `PROFILE`. These are build configurations, not device-compatibility guarantees.

## 4. Implications for LacikaXD

The project's WSL2 Ubuntu environment is useful for source inspection, Git operations, static analysis, documentation, and independent host-side tools. The inspected upstream external build instructions depend on macOS SDK/Xcode inputs and Apple-specific tooling. Therefore, the current WSL2 host check does not establish that the documented external XNU build can be performed in WSL.

The presence of ARM64 code in XNU does not establish support for the Moto G60. The documented Apple platform configuration identifiers cannot be substituted with a Qualcomm SoC identifier. A Moto G60 port would require separate platform bring-up research and implementation, including boot handoff, memory map, interrupt controller, timers, CPU topology, device tree/platform description, and hardware drivers. Each item remains unverified for this XNU baseline on `hanoip`.

## 5. Evidence and status

| Claim | Evidence level | Status |
|---|---|---|
| Public XNU tag exists | Git tag checkout | Verified |
| Exact commit recorded | `git rev-parse HEAD` | Verified |
| Major source directories exist | Filesystem inspection | Verified |
| Upstream external build prerequisites identified | Checked-out upstream README | Inspected |
| XNU builds successfully on WSL2 | No build attempted | Unknown |
| XNU builds successfully on supported macOS host | No build attempted | Unknown |
| XNU boots in QEMU | No test attempted | Unknown |
| XNU boots on Moto G60 | No test attempted | Unknown |
| Complete proprietary iOS 26.5 environment available | Not supplied by public XNU source | Not established |

## 6. Next research tasks

1. Inspect `config/`, ARM64 platform configuration files, and build-rule conditionals to understand how upstream selects supported platforms.
2. Trace ARM64 startup and platform initialization in the pinned source.
3. Compare the upstream platform assumptions with documented Moto G60 (`hanoip`) hardware facts.
4. Determine whether a supported macOS build environment is available before attempting any upstream build.
5. Keep host tests, QEMU tests, and physical-device tests as separate evidence levels.

## 7. Safety and project integrity

No kernel build, device modification, flashing, or boot attempt was performed as part of this audit. Do not label any component as working based only on source presence, compilation, or host tests.

**Current project status: DEVELOPMENT — NOT BOOTED.**

This document records research findings and does not claim that a Moto G60 Darwin/XNU port exists or that public XNU source contains the complete proprietary iOS operating system.
