# LacikaXD

**An independent Darwin/XNU research and development project by [LacikaLabs](https://github.com/LacikaLabs).**

LacikaXD investigates whether components of Apple's open-source Darwin/XNU ecosystem can be studied and adapted for the **Motorola Moto G60** (`hanoip`). Darwin 27.2 and iOS 27.2 are exploratory targets; neither is running on the device.

> **Current status: DEVELOPMENT — NOT BOOTED.** Initial repository tooling is being developed. There is no working Moto G60 port or verified device boot.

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

## Development quick start

The first development helper checks the local environment without changing it:

```sh
make help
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
- [ ] Pin an exact upstream XNU source release and record its provenance
- [ ] Audit the selected release's build prerequisites and supported configurations
- [ ] Establish a reproducible source workspace
- [ ] Document a controlled QEMU research target
- [ ] Develop and test isolated, non-device-specific components
- [ ] Reassess hanoip platform feasibility using implementation evidence

## Important scope notes

Darwin is not the same thing as a complete iOS installation. A genuine XNU kernel or Darwin userspace does not automatically provide Apple's proprietary iOS frameworks, services, applications, device firmware or signing infrastructure. iOS 27.2 support is a research question, not a promised deliverable.

LacikaXD does not currently provide installation or flashing instructions. Do not treat experimental files as suitable for a physical device.

## Upstream references

- [Apple Open Source](https://opensource.apple.com/)
- [Apple XNU source](https://github.com/apple-oss-distributions/xnu)
- [Apple XNU build instructions](https://github.com/apple-oss-distributions/xnu/blob/main/README.md)
- [HakiOS](https://github.com/HakiOS) — independent project used only as an architectural study reference.

## Disclaimer

LacikaXD is an independent community research project and is not affiliated with, endorsed by, or sponsored by Apple Inc. or Motorola Mobility LLC. Apple, Darwin, XNU and iOS are names or trademarks associated with their respective owners.

## License

Original LacikaXD contributions are offered under the Apache License 2.0 unless a file or directory states otherwise. Third-party components retain their own licenses. See [LICENSE](LICENSE).
