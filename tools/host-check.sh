#!/bin/sh
# Read-only host inventory for LacikaXD development.
# This script does not install packages, download source, or modify the device.

set -u

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT_DIR" || exit 1

printf '%s\n' "=== LacikaXD host check ==="
printf 'Repository: %s\n' "$ROOT_DIR"
printf 'Kernel: '
uname -srm 2>/dev/null || printf '%s\n' "unknown"

if [ -f /proc/version ] && grep -qi microsoft /proc/version 2>/dev/null; then
    printf '%s\n' "Environment: WSL"
elif [ "$(uname -s 2>/dev/null || true)" = "Darwin" ]; then
    printf '%s\n' "Environment: macOS"
elif [ -n "${PREFIX:-}" ] && printf '%s' "$PREFIX" | grep -qi termux; then
    printf '%s\n' "Environment: Termux"
else
    printf '%s\n' "Environment: other Unix-like host"
fi

printf '\n%s\n' "=== Required research tools ==="
missing=0
for tool in git make clang python3; do
    if command -v "$tool" >/dev/null 2>&1; then
        printf '[OK] %s: ' "$tool"
        case "$tool" in
            git) git --version 2>/dev/null ;;
            make) make --version 2>/dev/null | sed -n '1p' ;;
            clang) clang --version 2>/dev/null | sed -n '1p' ;;
            python3) python3 --version 2>&1 ;;
        esac
    else
        printf '[MISSING] %s\n' "$tool"
        missing=1
    fi
done

printf '\n%s\n' "=== Repository state ==="
if git rev-parse --show-toplevel >/dev/null 2>&1; then
    git status --short --branch
else
    printf '%s\n' "Not inside a Git working tree."
fi

printf '\n%s\n' "=== Available filesystem space ==="
df -h . 2>/dev/null || printf '%s\n' "Disk-space report unavailable."

printf '\n%s\n' "=== Interpretation ==="
printf '%s\n' "This is a read-only inventory of basic research tools."
printf '%s\n' "It does NOT validate an XNU build, Apple SDK/KDK availability,"
printf '%s\n' "ARM64 platform support, or Moto G60 boot compatibility."
printf '%s\n' "Apple's documented external build process uses version-matched"
printf '%s\n' "Apple development inputs; check upstream instructions for the"
printf '%s\n' "exact XNU release before attempting a build."

if [ "$missing" -ne 0 ]; then
    printf '\n%s\n' "Result: one or more basic research tools are missing."
    exit 1
fi

printf '\n%s\n' "Result: basic host tools detected."
exit 0
