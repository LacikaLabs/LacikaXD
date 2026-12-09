SHELL := /bin/sh

include config/versions.mk

XNU_SOURCE_DIR ?= ../src/xnu-12377.121.6

.PHONY: help versions host-check check-scripts xnu-source-check

help:
	@printf '%s\n' "LacikaXD development targets:"
	@printf '%s\n' "  make versions          Show pinned project version configuration"
	@printf '%s\n' "  make host-check        Run the read-only host inventory"
	@printf '%s\n' "  make check-scripts     Check shell and Python helper syntax"
	@printf '%s\n' "  make xnu-source-check  Verify the external pinned XNU checkout"
	@printf '%s\n' "  XNU_SOURCE_DIR=PATH    Override the external XNU source path"

versions:
	@printf '%s\n' "LacikaXD version configuration:"
	@printf '  iOS research target: %s\n' "$(PROJECT_IOS_TARGET)"
	@printf '  Darwin version:      %s\n' "$(PROJECT_DARWIN_TARGET)"
	@printf '  XNU source baseline: %s\n' "$(PROJECT_XNU_BASELINE_TAG)"
	@printf '  Device:              %s (%s)\n' "$(PROJECT_DEVICE)" "$(PROJECT_DEVICE_CODENAME)"
	@printf '  Status:              %s\n' "$(PROJECT_STATUS)"

host-check:
	@sh tools/host-check.sh

check-scripts:
	@sh -n tools/host-check.sh
	@python3 -c 'import ast, pathlib; ast.parse(pathlib.Path("tools/xnu-source-check.py").read_text(encoding="utf-8"))'
	@printf '%s\n' "Shell and Python syntax checks passed."

xnu-source-check:
	@python3 tools/xnu-source-check.py --source "$(XNU_SOURCE_DIR)"
