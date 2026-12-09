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

A successful result means only that basic research tools were detected. It is **not** an XNU build test and does not establish ARM64 platform or Moto G60 compatibility.

## Adding tools

- Prefer read-only diagnostics by default.
- Make destructive or device-affecting actions opt-in and separately reviewed.
- Never store proprietary firmware, signing keys, private dumps, or credentials in the repository.
- Record tool versions and reproducible outputs when reporting a result.
