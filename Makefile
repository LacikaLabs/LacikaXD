SHELL := /bin/sh

include config/versions.mk

.PHONY: help versions host-check check-scripts

help:
	@printf '%s\n' "LacikaXD development targets:"
	@printf '%s\n' "  make versions      Show pinned project version configuration"
	@printf '%s\n' "  make host-check    Run the read-only host inventory"
	@printf '%s\n' "  make check-scripts Check shell script syntax"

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
	@printf '%s\n' "Shell syntax checks passed."
