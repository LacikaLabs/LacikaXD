# Research 1.7 — Genuine Darwin Userspace Architecture

**Project:** LacikaXD  
**Target:** Motorola Moto G60 (hanoip)  
**Research status:** DOCUMENTATION / INVESTIGATION  
**Boot status:** NOT BOOTED  
**Scope:** Darwin userspace concepts and open-source component research

## 1. Purpose

XNU is the kernel. A usable Darwin operating-system environment also needs userspace programs, libraries, runtime components, service management, configuration, and a compatible filesystem layout.

This document maps those layers at a conceptual level. It does not claim that a complete, current Apple userspace can be assembled from public source releases, nor that any of these components currently run on hanoip.

## 2. Kernel space and user space

Kernel space is where XNU executes privileged kernel code. User space is the collection of process address spaces used by ordinary programs and system services. Programs use documented system interfaces and libraries to request kernel services; they do not directly become kernel code.

A simplified dependency view is:

```text
Applications and command-line tools
                |
System services and daemons
                |
Runtime and system libraries
                |
System-call / Mach interfaces
                |
             XNU
       (Mach + BSD + IOKit)
```

This is a conceptual layering diagram, not a strict startup order. Processes can depend on multiple libraries and services, and some interfaces cross these boundaries in different ways.

## 3. Important userspace components

### 3.1 launchd

`launchd` is Apple's service and process manager. It is responsible for starting and supervising services and handling aspects of system initialization. Its role makes it a central part of a Darwin userspace.

Research questions:
- Which public launchd source release is compatible with the intended XNU/Darwin release?
- What configuration format and service dependencies are required?
- Which services must start before networking, logging, storage, and interactive access are useful?

A launchd source tree alone is not a complete userspace.

### 3.2 dyld

`dyld` is the dynamic linker used to load Mach-O programs and their dependent dynamic libraries. A working loader must agree with the executable format, architecture, ABI, library paths, shared-cache assumptions (where applicable), and the rest of the system.

A successful kernel boot does not prove that dyld can launch a real userspace program.

### 3.3 libSystem and foundational libraries

Darwin programs commonly depend on a collection of system libraries exposed through the system runtime, including C/POSIX interfaces, system-call wrappers, threading, memory allocation, and platform support.

The exact component boundaries and packaging vary by OS release. The LacikaXD investigation must match source versions rather than combining arbitrary files from unrelated Apple releases.

### 3.4 libdispatch

`libdispatch` implements Grand Central Dispatch APIs for concurrency and task scheduling in user programs. It is a userspace library, not a replacement for the kernel scheduler.

### 3.5 Objective-C runtime

`objc4` provides the Objective-C runtime. It is relevant to applications and higher-level system software that use Objective-C, but it does not by itself provide UIKit, AppKit, or the complete Apple application environment.

### 3.6 Daemons, services, and command-line tools

A practical system also needs suitable background services and administrative tools. Examples in Darwin-derived environments include logging, notification, network configuration, name service, and service discovery components.

Each service has dependencies. It must not be labelled functional merely because its source code exists or it compiles.

## 4. Darwin is not the complete iOS application platform

Apple's archived architecture documentation distinguishes Darwin's core operating-system foundation from additional proprietary OS X application and graphics layers. The same caution applies when discussing iOS: public XNU and Darwin-related source releases do not amount to a complete iOS installation.

LacikaXD must keep these categories separate:

- **Public-source Darwin/XNU components:** code Apple has actually published, subject to the relevant component licence and release version.
- **Open-source third-party components:** code from independent projects, subject to their own licences and compatibility constraints.
- **Proprietary Apple components:** frameworks, services, assets, firmware, and application layers that are not supplied as a complete public-source Darwin userspace.

Therefore, building a Darwin-like command-line environment would not mean that UIKit, SpringBoard, the App Store, or the full iOS interface is available.

## 5. Source research starting points

These repositories and documents are starting points for source inspection, not proof of compatibility with the Moto G60:

- Apple XNU: https://github.com/apple-oss-distributions/xnu
- Apple dyld: https://github.com/apple-oss-distributions/dyld
- Apple launchd: https://github.com/apple-oss-distributions/launchd
- Apple open-source releases: https://opensource.apple.com/
- Apple's archived Kernel Architecture Overview: https://developer.apple.com/library/archive/documentation/Darwin/Conceptual/KernelProgramming/Architecture/Architecture.html
- Apple's archived BSD Overview: https://developer.apple.com/library/archive/documentation/Darwin/Conceptual/KernelProgramming/BSD/BSD.html
- PureDarwin source-tree handbook (community project; useful as an example of assembling components, not an Apple specification): https://puredarwin.org/handbook/source-tree.html

## 6. Relevance to LacikaXD

For hanoip, userspace compatibility is currently **unknown**. Before attempting to run it, the project would need to establish:

1. A coherent, version-matched set of userspace source components.
2. An ARM64 build configuration and compatible Mach-O binaries.
3. A working dynamic loader and the libraries required by the first process.
4. A viable initial service configuration and minimal set of daemons.
5. A filesystem layout and required device interfaces.
6. Evidence from staged tests that distinguishes host builds, emulation, and physical-device execution.

Android's existing userspace is not a drop-in Darwin userspace. Android and Darwin have different runtime, service, binary, and system-interface expectations.

## 7. Evidence rules

For every component, record:
- exact upstream repository and release/tag/commit;
- licence and redistribution conditions;
- target architecture and build result;
- dependencies and expected filesystem paths;
- test environment (host, emulator, or physical Moto G60);
- exact observed result and known limitations.

A successful compile is only a build result. It does not prove that the component starts, works with XNU, or supports the target hardware.

## 8. Current conclusion

Darwin userspace is a separate major engineering layer above XNU. The kernel, dynamic loader, system libraries, service manager, daemons, and tools must work together. LacikaXD has not demonstrated a bootable Darwin userspace on hanoip.

**Status: RESEARCH — NOT BOOTED.**
