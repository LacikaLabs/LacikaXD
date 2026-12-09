# LacikaXD

**An independent Darwin/XNU research and development project by [LacikaLabs](https://github.com/LacikaLabs).**

LacikaXD investigates whether components of Apple's open-source Darwin/XNU ecosystem can be studied and adapted for the **Motorola Moto G60** (`hanoip`). The project's selected research target is **iOS 26.5 / Darwin 25.5.0**, using Apple's public **XNU `xnu-12377.121.6`** tag as its source baseline.

> **Current status: DEVELOPMENT — NOT BOOTED.** The project has a pinned upstream XNU manifest, a read-only source checker, a validated kernel research configuration generator, and an initial standalone Qualcomm hanoip platform descriptor and a host-tested boot-information metadata interface. No working Moto G60 port or verified device boot exists.

## Selected version baseline

| Item | Selection |
|---|---|
| iOS research target | 26.5 |
| Darwin version | 25.5.0 |
| Public XNU source baseline | `xnu-12377.121.6` |
| XNU source commit | `ac9718fb1af618d5ce8678d0dc6e8a58f252216f` |
| Target device | Motorola Moto G60 (`hanoip`) |
| Project status | DEVELOPMENT — NOT BOOTED |

The XNU tag is a public source baseline associated with the Darwin 25.5 / iOS 26.5 generation. It is not a complete iOS 26.5 source tree, and selecting it does not establish that it builds in this WSL environment or supports the Moto G60.

## Repository layout

| Path | Purpose |
|---|---|
| `boot/` | Boot-chain and loader research |
| `xnu/` | Upstream manifest, patch policy and original XNU changes |
| `platform/qualcomm/hanoip/` | Qualcomm target descriptor and boot-information interface |
| `darwin/` | Darwin userspace research |
| `ios/` | iOS compatibility notes; no proprietary system files |
| `devices/hanoip/` | Moto G60 device research |
| `drivers/` | Hardware-driver research and status |
| `qemu/` | Virtual-machine experiments |
| `tools/` | Host-side development helpers |
| `tests/` | Reproducible checks and test notes |
| `research/` | Compatibility investigations |
| `docs/` | Project architecture and contribution documentation |
| `config/` | Project version metadata |
| `configs/` | Device research profiles |

## Development quick start

Run these from the repository root:

```sh
make help
make versions
make check-scripts
make host-check
make xnu-source-check
make kernel-config
make kernel-config-test
make platform-test
make boot-info-test
```

The XNU source check verifies the identity of the external upstream checkout. The kernel configuration generator validates a LacikaXD research profile and emits JSON metadata. The hanoip platform and boot-information components are standalone C code; their host tests validate metadata only. The boot-information structure is not Apple's boot ABI and is not consumed by a loader or XNU. These tools do not build XNU or validate the phone target.

Read [platform/qualcomm/hanoip/README.md](platform/qualcomm/hanoip/README.md), [tools/README.md](tools/README.md), and [xnu/README.md](xnu/README.md) for details.

## Development principles

1. **Evidence first:** a feature is not marked working without a reproducible test.
2. **No false boot claims:** successful host tests do not prove phone compatibility.
3. **Respect upstream licenses:** preserve notices and license terms for all third-party code.
4. **No proprietary firmware in Git:** Apple firmware, iOS system images, signing material and other restricted files are not included.
5. **Original implementation:** HakiOS and other projects may be studied as architectural references; their code is not copied without permission and license review.
6. **Safe iteration:** initial development helpers do not change phone boot settings or modify the device.

## Current development milestones

- [x] Initial research documentation
- [x] Read-only host environment checker
- [x] Pinned Apple XNU source manifest
- [x] Read-only XNU source identity checker
- [x] Original XNU patch integration policy
- [x] Initial hanoip kernel research profile
- [x] Validated kernel research configuration generator
- [x] Unit tests for configuration generation and validation
- [x] Run and verify the generator and tests in WSL
- [x] Initial standalone Qualcomm hanoip platform descriptor
- [x] Host tests for platform descriptor metadata
- [x] Initial LacikaXD boot-information interface and metadata validator
- [x] Host tests for boot-information validation
- [ ] Trace potential XNU build options to the pinned source
- [ ] Audit build prerequisites and establish a supported XNU build environment
- [ ] Integrate a verified boot handoff with an actual loader and XNU entry path
- [ ] Implement and validate ARM64 platform initialization interfaces
- [ ] Reassess Moto G60 feasibility using implementation evidence

## Important scope notes

Darwin is not the same thing as a complete iOS installation. A genuine XNU kernel or Darwin userspace does not automatically provide Apple's proprietary iOS frameworks, services, applications, device firmware or signing infrastructure. **iOS 26.5 is the project's research target, not a promise of a complete iOS port.**

The public XNU source baseline is not itself an iOS system image. No proprietary Apple system files are included in the repository.

The initial hanoip C components are not yet included in Apple's XNU build. They define target and boot-handoff metadata only; they do not initialize hardware, implement a Platform Expert, or provide a boot path. The boot-information structure is LacikaXD-owned and is not ABI-compatible with Apple's boot_args.

LacikaXD does not currently provide installation or flashing instructions. Do not treat experimental files as suitable for a physical device.

## Upstream references

- [Apple Open Source](https://opensource.apple.com/)
- [Apple XNU source repository](https://github.com/apple-oss-distributions/xnu)
- [Selected XNU source tag: xnu-12377.121.6](https://github.com/apple-oss-distributions/xnu/tree/xnu-12377.121.6)
- [Apple XNU build instructions](https://github.com/apple-oss-distributions/xnu/blob/main/README.md)
- [HakiOS](https://github.com/HakiOS) — independent project used only as an architectural study reference.

## Disclaimer

LacikaXD is an independent community research project and is not affiliated with, endorsed by, or sponsored by Apple Inc. or Motorola Mobility LLC. Apple, Darwin, XNU and iOS are names or trademarks associated with their respective owners.

## License

Original LacikaXD contributions are offered under the Apache License 2.0 unless a file or directory states otherwise. Third-party components retain their own licenses. See [LICENSE](LICENSE).
