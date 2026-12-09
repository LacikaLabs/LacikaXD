SHELL := /bin/sh

include config/versions.mk

XNU_SOURCE_DIR ?= ../src/xnu-12377.121.6
CC ?= cc
PLATFORM_TEST_BIN ?= /tmp/lacikaxd-hanoip-platform-test
BOOT_INFO_TEST_BIN ?= /tmp/lacikaxd-hanoip-boot-info-test

.PHONY: help versions host-check check-scripts xnu-source-check kernel-config kernel-config-test platform-test boot-info-test

help:
	@printf '%s\n' "LacikaXD development targets:"
	@printf '%s\n' "  make versions          Show pinned project version configuration"
	@printf '%s\n' "  make host-check        Run the read-only host inventory"
	@printf '%s\n' "  make check-scripts     Check shell and Python helper syntax"
	@printf '%s\n' "  make xnu-source-check  Verify the external pinned XNU checkout"
	@printf '%s\n' "  make kernel-config     Generate the hanoip research configuration"
	@printf '%s\n' "  make kernel-config-test Run generator unit tests"
	@printf '%s\n' "  make platform-test     Build and run the hanoip C metadata tests"
	@printf '%s\n' "  make boot-info-test    Build and run the hanoip boot metadata tests"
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
	@python3 -c 'import ast, pathlib; [ast.parse(pathlib.Path(p).read_text(encoding="utf-8")) for p in ("tools/xnu-source-check.py", "tools/kernel-config.py", "tests/test_kernel_config.py")]'
	@printf '%s\n' "Shell and Python syntax checks passed."

xnu-source-check:
	@python3 tools/xnu-source-check.py --source "$(XNU_SOURCE_DIR)"

kernel-config:
	@python3 tools/kernel-config.py

kernel-config-test:
	@python3 -m unittest discover -s tests -p 'test_kernel_config.py' -v

platform-test:
	@$(CC) -std=c11 -Wall -Wextra -Werror -pedantic \
		-Iplatform/qualcomm/hanoip \
		platform/qualcomm/hanoip/platform.c tests/test_hanoip_platform.c \
		-o "$(PLATFORM_TEST_BIN)"
	@"$(PLATFORM_TEST_BIN)"
	@printf '%s\n' "Hanoip platform descriptor tests passed."

boot-info-test:
	@$(CC) -std=c11 -Wall -Wextra -Werror -pedantic \
		-Iplatform/qualcomm/hanoip/boot \
		platform/qualcomm/hanoip/boot/boot_info.c tests/test_hanoip_boot_info.c \
		-o "$(BOOT_INFO_TEST_BIN)"
	@"$(BOOT_INFO_TEST_BIN)"
