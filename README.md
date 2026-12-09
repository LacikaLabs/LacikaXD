# LacikaXD

**An independent Darwin/XNU research and development project by [LacikaLabs](https://github.com/LacikaLabs).**

LacikaXD investigates whether components of Apple's open-source Darwin/XNU ecosystem can be studied and adapted for the **Motorola Moto G60** (`hanoip`). The project's selected research target is **iOS 26.5 / Darwin 25.5.0**, using Apple's public **XNU `xnu-12377.121.6`** tag as its source baseline.

> **Current status: DEVELOPMENT — NOT BOOTED.** Initial repository tooling and source-version configuration are being developed. There is no working Moto G60 port or verified device boot.

## Selected version baseline

| Item | Selection |
|---|---|
| iOS research target | 26.5 |
| Darwin version | 25.5.0 |
| Public XNU source baseline | `xnu-12377.121.6` |
| XNU source tag | [Apple XNU tag](https://github.com/apple-oss-distributions/xnu/tree/xnu-12377.121.6) |
| Target device | Motorola Moto G60 (`hanoip`) |
| Project status | DEVELOPMENT — NOT BOOTED |

The XNU tag is a public source baseline associated with the Darwin 25.5 / iOS 26.5 generation. It is not a complete iOS 26.5 source tree, and selecting it does not establish that it builds in this WSL environment or supports the Moto G60. The exact upstream tag and version mapping must remain traceable as development proceeds.

The version values are maintained in [config/versions.mk](config/versions.mk).

## Project goals

- Study Apple's published XNU and Darwin source under their original licenses.
- Understand boot architecture and loader requirements.
- Document Moto G60 hardware and compatibility constraints.
- Investigate a Darwin userspace in a controlled virtual environment.
- Track driver research with evidence and reproducible tests.
- Clearly separate open-source Darwin components from proprietary iOS components.

## Repository layout

| Path | Purpose |
|---|---|
| `boot/` | Boot-chain and loader research |
| `xnu/` | XNU source references, configuration notes and original patches |
| `darwin/` | Darwin userspace research |
| `ios/` | iOS compatibility notes; no proprietary system files |
| `devices/hanoip/` | Moto G60 device research |
| `drivers/` | Hardware-driver research and status |
| `qemu/` | Virtual-machine experiments |
| `tools/` | Host-side development helpers |
| `tests/` | Reproducible checks and test notes |
| `research/` | Compatibility investigations |
| `docs/` | Project architecture and contribution documentation |
| `config/` | Explicit project version and build configuration |

## Development quick start

The initial development helpers check the local environment without changing it:

```sh
make help
make versions
make check-scripts
make host-check
```

The host check looks for basic research tools (Git, Make, Clang, and Python 3), reports the environment and disk space, and displays Git status. It does **not** build XNU or validate the phone target.

Read [tools/README.md](tools/README.md) before adding or running project helper scripts.

## Development principles

1. **Evidence first:** a feature is not marked working without a reproducible test.
2. **No false boot claims:** successful emulator tests do not prove phone compatibility.
3. **Respect upstream licenses:** preserve notices and license terms for all third-party code.
4. **No proprietary firmware in Git:** Apple firmware, iOS system images, signing material and other restricted files are not included.
5. **Original implementation:** HakiOS and other projects may be studied as architectural references; their code is not copied without permission and license review.
6. **Safe iteration:** initial development helpers are read-only; phone boot configuration is not changed as part of routine research.

## Research completed

The initial eight-topic research programme has been documented under [research/](research/), including:
- Moto G60 hardware inventory;
- XNU and ARM64 architecture;
- XNU startup sequence and Platform Expert concepts;
- Qualcomm hardware and driver compatibility;
- Darwin userspace architecture;
- build requirements and feasibility review.

Research completion does not mean implementation or device compatibility is complete.

## Current development milestones

- [x] Initial research documentation
- [x] Add a read-only host environment checker
- [x] Add basic Makefile targets for helper checks
- [x] Select and record a public XNU source baseline for the iOS 26.5 / Darwin 25.5.0 research target
- [ ] Audit the selected release's build prerequisites and supported configurations
- [ ] Establish a reproducible source workspace
- [ ] Document a controlled QEMU research target
- [ ] Develop and test isolated, non-device-specific components
- [ ] Reassess hanoip platform feasibility using implementation evidence

## Important scope notes

Darwin is not the same thing as a complete iOS installation. A genuine XNU kernel or Darwin userspace does not automatically provide Apple's proprietary iOS frameworks, services, applications, device firmware or signing infrastructure. **iOS 26.5 is the project's research target, not a promise of a complete iOS port.**

The public XNU source baseline is not itself an iOS system image. No proprietary Apple system files are included in this repository.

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
