/* SPDX-License-Identifier: Apache-2.0 */
#include "boot_info.h"

#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static struct lacika_boot_info
valid_info(void)
{
    struct lacika_boot_info info;

    memset(&info, 0, sizeof(info));
    info.struct_size = (uint32_t)sizeof(info);
    info.version = LACIKA_BOOT_INFO_VERSION;
    info.architecture = LACIKA_BOOT_ARCH_ARM64;
    info.memory_base = UINT64_C(0x40000000);
    info.memory_size = UINT64_C(0x40000000);
    info.kernel_base = UINT64_C(0x41000000);
    info.kernel_size = UINT64_C(0x01000000);
    info.device_tree_address = UINT64_C(0x7F000000);
    info.device_tree_size = UINT32_C(0x10000);
    (void)strcpy(info.command_line, "lacikaxd.host-test=1");
    return info;
}

int
main(void)
{
    struct lacika_boot_info info = valid_info();

    assert(lacika_boot_info_is_valid(&info));
    assert(!lacika_boot_info_is_valid(NULL));

    info.version++;
    assert(!lacika_boot_info_is_valid(&info));

    info = valid_info();
    info.architecture = 0;
    assert(!lacika_boot_info_is_valid(&info));

    info = valid_info();
    info.kernel_base = UINT64_C(0x7F000000);
    info.kernel_size = UINT64_C(0x02000000);
    assert(!lacika_boot_info_is_valid(&info));

    info = valid_info();
    info.device_tree_address = UINT64_MAX - 8;
    info.device_tree_size = 32;
    assert(!lacika_boot_info_is_valid(&info));

    info = valid_info();
    memset(info.command_line, 'x', sizeof(info.command_line));
    assert(!lacika_boot_info_is_valid(&info));

    puts("Hanoip boot-information tests passed.");
    return 0;
}
