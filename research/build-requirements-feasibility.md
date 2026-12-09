# Research 1.8 — Build Requirements and Feasibility Review

**Project:** LacikaXD  
**Target:** Motorola Moto G60 (XT2135-2, hanoip)  
**Research status:** INITIAL FEASIBILITY REVIEW  
**Boot status:** NOT BOOTED  
**Target concept:** Genuine Darwin/XNU research on ARM64 hardware; iOS 27.2 remains exploratory and unverified.

## 1. Executive conclusion

LacikaXD is a technically meaningful research project, but a bootable Darwin/XNU system on the Moto G60 is **not currently demonstrated** and cannot be promised from the available evidence.

The fact that XNU has ARM64 support does not mean it supports every ARM64 board. A phone-specific platform port, boot handoff, memory and interrupt setup, device support, and a compatible userspace would all be required.

A source build on a development computer would be an early milestone, not proof of phone compatibility.

## 2. What the upstream XNU documentation establishes

The Apple XNU README describes XNU as a hybrid kernel combining Mach, BSD components, and IOKit. It lists ARM64 among supported architectures and documents build variables such as:
- `SDKROOT`
- `ARCH_CONFIGS`
- `KERNEL_CONFIGS`
- `TARGET_CONFIGS` for documented platform-targeted builds

The README gives examples of building and staging kernel outputs. The external-developer instructions in Apple's macOS source documentation describe using Xcode/SDK inputs and, for Apple-silicon platform builds, a matching Kernel Debug Kit and platform configuration.

These instructions are not a recipe for a Snapdragon 732G phone. The publicly documented Apple platform configurations do not establish a ready-made `hanoip` target.

References:
- https://github.com/apple-oss-distributions/xnu
- https://github.com/apple-oss-distributions/xnu/blob/main/README.md
- https://github.com/apple-open-source/macos/blob/master/xnu/README.md

## 3. Build environment requirements

A serious investigation needs a reproducible host environment with:
- Git and a way to pin exact upstream commits/tags.
- A compatible compiler toolchain (Clang/LLVM and linker versions selected for the source release).
- Make and the build utilities required by the selected source trees.
- The correct SDK and any additional headers or build inputs required by that release.
- Python or other scripting runtimes where individual projects require them.
- Enough disk space for source trees, intermediate objects, symbols, and build outputs.
- A way to preserve logs and record exact tool versions.

The exact dependency list must be derived from the chosen XNU release and its build documentation. Do not assume that installing a generic LLVM package is sufficient.

### Host versus target

The host is the computer that compiles and tests the source. The target is the hardware intended to run the result.

LacikaLabs' known development setup includes Windows 11 with WSL2 Ubuntu 24.04 and an ARM64 Android Termux environment. These are useful for repository work, source inspection, scripts, and some host-side experiments. They do not automatically reproduce Apple's documented Xcode/KDK build environment or prove that a kernel built there will boot on hanoip.

A Mac is not automatically a solution either: even a successful Apple-platform build would still need a separately engineered and validated Moto G60 platform port.

## 4. Target-specific engineering requirements

Before a physical-device boot could be considered, the project would need evidence and implementation for the following areas:

1. **CPU and platform initialization** — correct ARM64 startup assumptions, CPU identification, exception levels, and multiprocessor handling.
2. **Memory map** — accurate physical memory regions, reserved areas, virtual memory setup, and safe ownership of memory passed from the preceding boot stage.
3. **Device tree / hardware description** — a verified description of the actual board and devices, with a clear mapping to the platform code expected by XNU.
4. **Interrupt controller and timers** — platform-specific interrupt routing and timer support.
5. **Boot handoff** — a documented interface between the existing boot environment and the kernel, including arguments, memory map, and device description.
6. **Storage and filesystem access** — a safe, understood path to read the files needed for a minimal system.
7. **Console and diagnostics** — a reliable way to observe early startup and failure information.
8. **Userspace** — a coherent ARM64 Darwin-compatible loader, libraries, initial process, service manager, and minimum services.
9. **Hardware drivers** — separate investigations for display, GPU, touch, Wi-Fi, Bluetooth, audio, sensors, power, and other devices. Each must be tested independently.

The Android device tree and Linux driver sources can provide useful hardware clues. They are not XNU platform support and are not automatically portable IOKit drivers.

## 5. Feasibility matrix

| Area | What is known | Current assessment |
|---|---|---|
| XNU source availability | Apple publishes XNU source | Researchable |
| ARM64 architecture | Listed by upstream XNU | Architecture support exists; board support unknown |
| Moto G60 hardware identity | XT2135-2 / hanoip; Snapdragon 732G family; Adreno 618 | Hardware reference available |
| Apple platform configuration for hanoip | No matching upstream target established | Major unknown |
| Bootloader-to-XNU handoff | No validated hanoip handoff established | Major unknown |
| XNU memory/interrupt platform support | No verified hanoip implementation | Not implemented / unknown |
| Moto G60 IOKit drivers | No verified native driver set established | Not demonstrated |
| Darwin userspace on hanoip | No successful execution demonstrated | Not demonstrated |
| Full iOS environment | Public Darwin/XNU source is not a complete iOS distribution | Not established; proprietary layers remain outside this source scope |
| Physical boot | No verified boot test | NOT BOOTED |

## 6. Version and source discipline

The project must not combine arbitrary XNU, dyld, launchd, SDK, and userspace snapshots and call the result a matching operating system.

For each selected component, record:
- exact version, tag, or commit;
- source URL and licence;
- required SDK/KDK or other inputs;
- supported architecture and platform assumptions;
- compiler and linker versions;
- build result and complete log;
- any patches, with a clear explanation of why they exist.

The label “Darwin 27.2” must be tied to a real, identifiable source/release set before it is treated as a build target. Do not infer a complete public source release or an iOS version mapping from a project name.

## 7. Recommended staged validation

These are research and test milestones, not instructions to alter the phone's boot configuration.

### Stage A — Reproducible source audit
Pin a specific XNU source release. Read its build requirements and identify which build configurations and platform assumptions are present.

### Stage B — Host-side build investigation
Determine whether the selected source can be built in a supported environment. Preserve the full build log. A host build proves only that the selected source compiled under those conditions.

### Stage C — Static target analysis
Compare the target's publicly documented hardware description with the platform interfaces XNU expects. Record missing pieces rather than filling gaps with guesses.

### Stage D — Emulation and isolated tests
Use appropriate emulation or host tests for components that can meaningfully be tested there. Clearly label these results; emulation does not prove physical Moto G60 compatibility.

### Stage E — Platform implementation review
Only after the preceding evidence exists should the project evaluate the scale of a dedicated hanoip platform implementation and the risks of any physical-device experiment.

### Stage F — Userspace validation
A kernel milestone and a userspace milestone must be tracked separately. A kernel reaching an early diagnostic point is not a working Darwin system.

## 8. Project scope and realistic milestones

A realistic first set of outcomes is:
- maintain accurate hardware and source documentation;
- pin a specific upstream XNU source version;
- document host build dependencies and reproducibility;
- understand the missing platform interfaces for hanoip;
- create small, independently testable research components;
- distinguish host, emulated, and physical-device results.

A later goal may be a minimal Darwin-like environment, but that depends on evidence from earlier stages. A full iOS interface, App Store, or proprietary Apple services are not implied by a successful XNU build.

## 9. Safety and integrity rules

- Do not claim a boot, driver, or feature works without a recorded test on the stated environment.
- Do not treat compilation, a passing host test, or a QEMU result as proof of physical-device support.
- Keep the phone's existing data and boot configuration protected during research.
- Do not distribute proprietary Apple firmware, system images, signing material, or other restricted assets.
- Preserve upstream notices and comply with each component's licence.
- Record failures and unknowns honestly; they are useful research results.

## 10. Final feasibility verdict

**Research feasibility:** GOOD. The public source, architecture documentation, and device references provide a meaningful basis for continued investigation.

**Host-side development feasibility:** PARTIAL / TO BE VERIFIED. The available WSL2 and Termux environments can support many research tasks, but the exact upstream build requirements must be checked against a pinned release.

**Moto G60 XNU boot feasibility:** UNKNOWN / HIGH RISK. No verified hanoip platform port, boot handoff, or complete driver set has been established.

**Complete iOS 27.2 environment:** NOT ESTABLISHED. Genuine XNU/Darwin work does not provide proprietary iOS frameworks and services automatically.

**Overall status: RESEARCH — NOT BOOTED.**
