# Development tools

Original host-side helper scripts live here. Each tool must document its inputs, outputs, dependencies, and safety limits.

## host-check.sh

A read-only inventory of the current development environment.

Run from the repository root:

```sh
make host-check
```

It reports the operating environment, checks for Git, Make, Clang, and Python 3, displays Git working-tree status, and reports available filesystem space.

The script does not install packages, download source, change boot settings, access privileged device interfaces, or modify the phone.

## xnu-source-check.py

A read-only checker for the external Apple XNU checkout.

Run from the repository root:

```sh
make xnu-source-check
```

The default source path is `../src/xnu-12377.121.6`. Override it when needed:

```sh
make xnu-source-check XNU_SOURCE_DIR="$HOME/src/xnu-12377.121.6"
```

The checker uses Python 3 and Git. It verifies the upstream remote, exact tag, exact commit, and selected source paths against `xnu/upstream.json`. It reports a dirty working tree as a warning and never changes the checkout.

A successful result confirms source identity only. It is not an XNU build test and does not establish ARM64 platform or Moto G60 compatibility.

## Adding tools

- Prefer read-only diagnostics by default.
- Make destructive or device-affecting actions opt-in and separately reviewed.
- Never store proprietary firmware, signing keys, private dumps, or credentials in the repository.
- Record tool versions and reproducible outputs when reporting a result.
