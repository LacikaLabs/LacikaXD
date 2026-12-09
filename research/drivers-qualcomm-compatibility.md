# Drivers and Qualcomm Hardware Compatibility Research

**Project:** LacikaXD  
**Target:** Motorola Moto G60 (hanoip / XT2135-2)  
**Status:** RESEARCH — NOT BOOTED  
**Research item:** 1.6 — Drivers and Qualcomm hardware compatibility

## Purpose

Study how operating-system drivers connect a kernel to hardware, what can be learned from existing Moto G60 Android/Linux device sources, and why those sources do not automatically provide XNU-compatible drivers.

## 1. XNU driver architecture

Apple's XNU README describes IOKit as its C++ driver API and identifies `iokit/` and `libkern/` as important source-tree areas. IOKit provides driver infrastructure; it does not mean every device has a compatible driver available.

Apple's driver-support documentation lists platform experts, device-tree support, power management and device families. The XNU device-tree support code builds an I/O Registry representation from platform-provided device-tree information. A hardware description helps identify devices and resources, but does not implement the driver that operates the hardware.

## 2. Moto G60 hardware facts to track

Public device references identify the Moto G60 as `hanoip`, model XT2135-2, using Qualcomm Snapdragon 732G / SM7150-AC and Adreno 618 graphics. The Motorola EU declaration confirms XT2135-2 and lists WLAN, Bluetooth, GPS and NFC radio capabilities. These facts identify hardware categories to investigate; they do not prove any XNU driver exists for them.

Note on naming: some community repositories and project names use `sm6150` in their organization or common-tree naming. Other device-specific references identify the Snapdragon 732G as SM7150-AC. LacikaXD should record the exact SoC identity from reliable device/vendor evidence and not infer it from a GitHub organization name.

## 3. Driver areas for investigation

| Hardware area | What a working driver/support stack would need to handle | Research status |
|---|---|---|
| Display / panel | Display controller, panel interface, modes and backlight | Unknown for XNU on hanoip |
| GPU | Adreno GPU command submission, memory management, synchronization and graphics interfaces | Unknown for XNU on hanoip |
| Touch / input | Touch controller events and input integration | Unknown for XNU on hanoip |
| Storage | UFS/eMMC controller path, partitions and filesystem integration | Exact device path and XNU support need verification |
| Wi-Fi | WLAN chipset, firmware interface, networking integration | Unknown for XNU on hanoip |
| Bluetooth | Bluetooth controller, firmware and host stack | Unknown for XNU on hanoip |
| Audio | Audio DSP/codec, routing, playback and capture | Unknown for XNU on hanoip |
| Camera | Sensors, camera interface, ISP and userspace support | Unknown for XNU on hanoip |
| Power / thermal | PMIC, battery telemetry, charging, thermal sensors and CPU power controls | Unknown for XNU on hanoip |
| Sensors / location | Sensor hub and GNSS interfaces | Unknown for XNU on hanoip |

This table is a research checklist, not a claim that the phone uses any particular unverified controller or that a driver is available.

## 4. What existing Android device sources can tell us

Public `hanoip` Android device-tree repositories provide useful evidence about the Android board configuration, build integration, proprietary-file lists, and related device components. They are valuable references for discovering hardware names, firmware dependencies, device nodes and configuration relationships.

However:

- Android device trees are not XNU platform implementations.
- Linux kernel drivers are not automatically portable to IOKit.
- Android vendor libraries and firmware may have separate licensing and compatibility requirements.
- A device-tree entry only describes hardware/resources; it does not prove a functional driver.
- A host-side test or QEMU test does not prove the physical Moto G60 works.

## 5. HakiOS as an architectural reference

The public HakiOS kernel repository describes a project combining Apple's open-source XNU with its own ARM64 loader, board descriptions, drivers and IOKit stand-ins for closed platform pieces. Its README explicitly distinguishes results seen on a phone, results in QEMU and host tests. That evidence-reporting approach is useful for LacikaXD.

LacikaXD can study the architecture and testing discipline, but should write its own implementation and documentation, respect upstream licenses, and independently verify every hardware claim. HakiOS results on another phone do not establish Moto G60 compatibility.

## 6. Evidence standard for LacikaXD

For each future driver, record:

1. Exact hardware component and how its identity was established.
2. Relevant public documentation or source reference.
3. Required firmware and whether its use is legally and technically available.
4. Driver implementation status (not started, research, prototype, integrated).
5. Test level (static/source review, host test, QEMU, physical device).
6. Exact test result and limitations.

Do not label a driver working based only on compilation, a device-tree entry, or a successful host test.

## Findings

- XNU uses IOKit as its C++ driver framework.
- Platform descriptions and drivers have different jobs: descriptions identify resources; drivers operate devices.
- The Moto G60's Snapdragon 732G / SM7150-AC and Adreno 618 identify major areas for compatibility research, not guaranteed support.
- Existing Android device sources are valuable references but are not drop-in XNU drivers.
- Driver compatibility for hanoip remains unverified.
- LacikaXD remains RESEARCH — NOT BOOTED.

## Sources

- [Apple XNU README](https://github.com/apple-oss-distributions/xnu/blob/main/README.md)
- [Apple Driver Support documentation](https://developer.apple.com/documentation/kernel/driver_support)
- [Apple XNU IOKit device-tree support](https://github.com/apple-oss-distributions/xnu/blob/main/iokit/Kernel/IODeviceTreeSupport.cpp)
- [HakiOS XNU kernel repository](https://github.com/oosexgang/hakios-xnu-kernel)
- [Moto G60 hanoip Android device tree](https://github.com/motorola-sm6150-devs/android_device_motorola_hanoip)
- [Moto G60 device information](https://www.deviceinfo.app/devices/motorola/moto-g60/)
- [Motorola XT2135-2 EU Declaration of Conformity](https://en-gb.support.motorola.com/ci/fattach/get/79315385/1664922506/redirect/1/filename/XT2135-2_Moto%2BG60%2BVision%2BMC38C%2BRED%2BDoC.pdf)
