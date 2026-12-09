# Moto G60 (hanoip) — Hardware Research

**Research status:** IN PROGRESS  
**Device target:** Motorola Moto G60, model XT2135-2  
**Codename:** `hanoip`  
**Last reviewed:** 2026-12-09

This document records evidence gathered for LacikaXD's research phase. It does not claim that Darwin/XNU currently supports this device.

## 1. Confirmed device identity

| Item | Finding | Evidence |
|---|---|---|
| Product | Motorola moto g60 | Motorola EU Declaration of Conformity |
| Model | XT2135-2 | Motorola EU Declaration of Conformity |
| Device family/codename | hanoip (Moto G40 Fusion / Moto G60 family) | Community device-tree repositories |

Motorola's declaration identifies the market model as moto g60, XT2135-2. The hanoip device-tree project describes its target as the Moto G40 Fusion / Moto G60 family.

## 2. SoC and core hardware

A Team Win Recovery Project device-tree README lists these specifications for the G40/G60 hanoip family:

| Item | Reported specification |
|---|---|
| SoC | Qualcomm Snapdragon 732G / SM6150 |
| CPU | 8-core Kryo 470: 2 × 2.3 GHz Gold + 6 × 1.8 GHz Silver |
| GPU | Qualcomm Adreno 618 |
| Memory configurations | 4 GB / 6 GB |
| Display | 6.81-inch, 1080 × 2400 |
| Storage configurations | 64 GB / 128 GB |

**Caution:** This is a community-maintained recovery/device-tree specification, not a Motorola engineering schematic. The G40 and G60 share the hanoip family tree, so model-specific differences must be checked before treating every family entry as a precise XT2135-2 fact. The user's own device reports 6 GB RAM.

## 3. Connectivity listed by Motorola

Motorola's EU declaration lists WLAN, Bluetooth 5.0, GPS, GLONASS, Galileo, FM reception and NFC, along with cellular radio bands and Wi-Fi 802.11a/b/g/n/ac.

This confirms that these capabilities are part of the certified product description. It does **not** identify every chip, bus, firmware dependency, or driver interface needed to support them in another operating system.

## 4. What this tells us about Darwin/XNU

Apple's public XNU README describes XNU as a hybrid kernel combining Mach, FreeBSD-derived components and IOKit. It states that XNU runs on ARM64 as well as x86_64.

That is only a general architecture fact. It does **not** establish support for:
- Qualcomm SM6150 platform initialization;
- the Moto G60's interrupt controller, timers or power management;
- its display, touch, GPU, camera, audio or sensor devices;
- its storage and boot chain;
- its Wi-Fi, Bluetooth, NFC or cellular hardware.

Those are separate research questions. Generic ARM64 support must not be confused with a working port to hanoip.

## 5. Research questions still open

- Identify the exact XT2135-2 board revision and hardware variants.
- Inspect the matching Motorola kernel source release and device-tree files.
- Map boot firmware stages and document the existing boot environment without modifying it.
- Identify display, touch, storage, audio, camera, sensor and connectivity components from reliable source evidence.
- Compare the device's ARM64 platform requirements with the public XNU source and its supported platform configurations.
- Determine which components have public documentation and which depend on proprietary firmware or vendor interfaces.

## 6. Evidence and references

1. Motorola, *EU Declaration of Conformity — XT2135-2 Moto G60*: https://en-us.support.motorola.com/ci/fattach/get/79315385/1664922506/redirect/1/filename/XT2135-2_Moto%2BG60%2BVision%2BMC38C%2BRED%2BDoC.pdf
2. Team Win, *android_device_motorola_hanoip* (community device-tree README): https://github.com/TeamWin/android_device_motorola_hanoip
3. moto-hanoip GitHub organization (device sources for the hanoip family; archived): https://github.com/moto-hanoip/
4. Apple Open Source, *XNU README*: https://github.com/apple-oss-distributions/xnu/blob/main/README.md
5. Motorola Mobility, kernel source release issue for build S2RIS32.32-20-9-9-2-3: https://github.com/MotorolaMobilityLLC/kernel-msm/issues/574

## 7. Current conclusion

The target is identified as the Moto G60 XT2135-2 in the hanoip family, and public community device-tree material reports the Snapdragon 732G / SM6150 and Adreno 618 platform.

**Darwin/XNU compatibility remains UNKNOWN. No Darwin kernel has been built for this device, and no boot has been confirmed.**

Research only — no flashing, bootloader changes, or device modifications are part of this phase.
