/* SPDX-License-Identifier: Apache-2.0 */
#ifndef LACIKAXD_HANOIP_BOOT_INFO_H
#define LACIKAXD_HANOIP_BOOT_INFO_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

#define LACIKA_BOOT_INFO_VERSION 1u
#define LACIKA_BOOT_COMMAND_LINE_SIZE 256u

enum lacika_boot_architecture {
    LACIKA_BOOT_ARCH_ARM64 = 1
};

/*
 * LacikaXD-owned handoff metadata.
 * This is NOT Apple's boot_args ABI and is not yet consumed by XNU or a
 * bootloader. Addresses are descriptive physical-address values; this
 * interface never dereferences them.
 */
struct lacika_boot_info {
    uint32_t struct_size;
    uint32_t version;
    uint32_t architecture;
    uint32_t reserved;
    uint64_t memory_base;
    uint64_t memory_size;
    uint64_t kernel_base;
    uint64_t kernel_size;
    uint64_t device_tree_address;
    uint32_t device_tree_size;
    char command_line[LACIKA_BOOT_COMMAND_LINE_SIZE];
};

/* Validate metadata and arithmetic only; no physical memory is accessed. */
bool lacika_boot_info_is_valid(const struct lacika_boot_info *info);

#endif
