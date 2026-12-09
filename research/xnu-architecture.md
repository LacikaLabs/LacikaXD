# Apple's XNU Architecture — Research Notes

**Project:** LacikaXD  
**Research phase:** 1.2 — XNU architecture  
**Status:** RESEARCH ONLY  
**Reviewed:** 2026-12-09

## 1. What is XNU?

XNU is Apple's open-source kernel and is part of Darwin, the operating-system foundation used by macOS and iOS. Apple describes XNU as a hybrid kernel combining:
- the Mach kernel;
- components derived from FreeBSD;
- IOKit, a C++ framework/API for device drivers.

Apple's current public XNU README says the kernel supports x86_64 and ARM64, including single-processor and multiprocessor configurations.

**Important distinction:** ARM64 support does not mean support for every ARM64 phone or SoC. A device still needs compatible platform initialization, memory and interrupt handling, drivers, firmware interfaces, and a suitable boot environment.

## 2. Major subsystems

### Mach — `osfmk/`

Mach-derived kernel facilities include:
- tasks and threads;
- virtual memory management;
- inter-process communication (IPC);
- scheduling and other core execution facilities.

Mach is a major foundation of XNU. It is not, by itself, the whole operating system.

### BSD — `bsd/`

The BSD portion provides Unix-style operating-system facilities, including:
- process and POSIX interfaces;
- system-call and file-system infrastructure;
- networking;
- security-related interfaces and mechanisms.

XNU combines these BSD-derived facilities with Mach rather than requiring applications to interact with Mach alone.

### IOKit — `iokit/` and `libkern/`

IOKit is Apple's C++ driver framework. It provides object-oriented infrastructure used by drivers and device services. The `libkern/` tree includes C++ IOKit library code used for drivers and kernel extensions.

IOKit is a framework, not a universal collection of drivers. A phone-specific driver or compatible implementation is still required for each relevant hardware function.

## 3. Other important source-tree areas

Apple's README identifies these top-level areas:

| Directory | Purpose described by Apple |
|---|---|
| `osfmk/` | Mach-based kernel subsystems |
| `bsd/` | BSD subsystems |
| `iokit/` | IOKit driver framework sources |
| `libkern/` | C++ IOKit library code |
| `libsa/` | Kernel bootstrap code |
| `libsyscall/` | System-call library interface for user programs |
| `pexpert/` | Platform-specific code, including interrupt handling and atomics |
| `security/` | Mandatory Access Check policy interfaces and implementation |
| `config/` | Exported API configurations for supported architectures/platforms |
| `tools/` | Testing, debugging and profiling utilities |

The directory names are useful starting points for source reading; they are not a complete description of every dependency or boot-time relationship.

## 4. Simplified conceptual model

A simplified way to think about the kernel is:

1. Platform-specific code provides hardware/architecture support needed by the kernel.
2. Mach provides core execution, memory and IPC facilities.
3. BSD provides Unix-style process, filesystem and networking facilities.
4. IOKit provides driver-framework infrastructure for hardware.
5. User-space programs communicate with kernel services through defined interfaces such as system calls and IPC.

This is a learning model, not a literal boot sequence or strict layered diagram. The subsystems interact.

## 5. What this means for LacikaXD

The Moto G60 is an ARM64 device, and Apple's public XNU README includes ARM64 among supported architectures. That is a useful starting point, but it is not evidence that XNU supports the Moto G60's Qualcomm platform.

Research still needed includes:
- the exact boot protocol and platform initialization expected by the relevant XNU version;
- how the target XNU version handles ARM64 platform configuration;
- the Moto G60's interrupt controller, timers, memory map and power-management interfaces;
- storage, display, touch, audio, GPU, camera, sensors and connectivity hardware;
- whether required drivers and firmware interfaces are available or could be implemented.

No compatibility conclusion can be drawn from the architecture overview alone.

## 6. Version and source caution

This document uses Apple's public XNU repository README as an architectural reference. It does not establish that the current public branch is the exact XNU revision used by any particular iOS release. LacikaXD's proposed Darwin/iOS version target must be checked against version-specific public source releases and build metadata before selecting a kernel revision.

## 7. References

1. Apple, XNU source repository and README: https://github.com/apple-oss-distributions/xnu
2. Apple, XNU README (source-tree overview): https://github.com/apple-oss-distributions/xnu/blob/main/README.md
3. Apple Open Source, Darwin: https://opensource.apple.com/

## 8. Current conclusion

XNU combines Mach, BSD-derived facilities and IOKit. Its public source tree also includes platform-specific code, bootstrap code, security interfaces and supporting libraries.

**LacikaXD status remains RESEARCH — NOT BOOTED.** This document is an architecture study, not a port, build, driver implementation or compatibility test.
