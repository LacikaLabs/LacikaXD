/* SPDX-License-Identifier: Apache-2.0 */
#include "boot_info.h"

#include <string.h>

static bool
range_end(uint64_t base, uint64_t size, uint64_t *end)
{
    if (size == 0 || end == NULL || UINT64_MAX - base < size) {
        return false;
    }

    *end = base + size;
    return true;
}

bool
lacika_boot_info_is_valid(const struct lacika_boot_info *info)
{
    uint64_t memory_end;
    uint64_t kernel_end;
    uint64_t device_tree_end;

    if (info == NULL ||
        info->struct_size != (uint32_t)sizeof(*info) ||
        info->version != LACIKA_BOOT_INFO_VERSION ||
        info->architecture != LACIKA_BOOT_ARCH_ARM64 ||
        info->reserved != 0) {
        return false;
    }

    if (!range_end(info->memory_base, info->memory_size, &memory_end) ||
        !range_end(info->kernel_base, info->kernel_size, &kernel_end) ||
        !range_end(info->device_tree_address,
                   info->device_tree_size,
                   &device_tree_end)) {
        return false;
    }

    if (info->kernel_base < info->memory_base ||
        kernel_end > memory_end) {
        return false;
    }

    (void)device_tree_end;

    if (memchr(info->command_line, '\0',
               sizeof(info->command_line)) == NULL) {
        return false;
    }

    return true;
}
