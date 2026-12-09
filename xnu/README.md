# XNU integration

LacikaXD uses Apple's published XNU source as an **external, pinned upstream checkout**. The project keeps its own integration metadata and future original changes in this repository; it does not silently fork, replace, or rewrite the upstream source.

## Pinned upstream baseline

The machine-readable source identity is recorded in [upstream.json](upstream.json):

- Repository: https://github.com/apple-oss-distributions/xnu
- Tag: `xnu-12377.121.6`
- Commit: `ac9718fb1af618d5ce8678d0dc6e8a58f252216f`
- Research target: Darwin 25.5.0 / iOS 26.5 generation
- Architecture under investigation: ARM64
- Device research target: Moto G60 / `hanoip`

This is a source baseline, not a claim that the selected tag is a complete iOS source tree or that it supports the Moto G60.

## External checkout

From the WSL Ubuntu environment, the expected sibling checkout is:

```sh
mkdir -p ~/src
cd ~/src
git clone --depth 1 --branch xnu-12377.121.6 \
  https://github.com/apple-oss-distributions/xnu.git \
  xnu-12377.121.6
```

If it already exists, do not clone it again. The checker accepts an alternate location through `XNU_SOURCE_DIR`.

## Verify source identity

From the LacikaXD repository root:

```sh
make xnu-source-check
```

Or provide an explicit path:

```sh
make xnu-source-check XNU_SOURCE_DIR="$HOME/src/xnu-12377.121.6"
```

The checker is read-only. It verifies the Git origin, exact tag, exact commit and a few expected source paths. It reports local modifications but does not discard or alter them.

A passing check confirms only that the external checkout matches the pinned source identity. It does **not** prove that XNU builds, that an ARM64 platform configuration is suitable, or that the Moto G60 can boot it.

## Where LacikaXD changes belong

- [patches/](patches/README.md): original, reviewed unified-diff patches against the pinned source.
- `xnu/upstream.json`: upstream repository and exact source identity.
- `tools/xnu-source-check.py`: read-only source identity checker.

Keep the upstream checkout separate from LacikaXD-authored changes. Do not copy Apple's entire source tree into this repository as an undocumented fork. Preserve upstream copyright and license notices in any derivative work.

## Build status

The upstream XNU build documentation describes an Apple toolchain and SDK-based build flow. The WSL source checker is not a build system. A supported build environment and the exact dependencies for this source tag must be established before attempting an upstream kernel build.

**Current status: SOURCE BASELINE PINNED — INTEGRATION CHECKER ADDED — NOT BUILT — NOT BOOTED.**
