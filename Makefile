SHELL := /bin/sh

.PHONY: help host-check check-scripts

help:
	@printf '%s\n' "LacikaXD development targets:"
	@printf '%s\n' "  make host-check   Run the read-only host inventory"
	@printf '%s\n' "  make check-scripts Check shell script syntax"

host-check:
	@sh tools/host-check.sh

check-scripts:
	@sh -n tools/host-check.sh
	@printf '%s\n' "Shell syntax checks passed."
