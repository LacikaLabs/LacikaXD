/*
 * Copyright (c) 2026 LacikaLabs
 * SPDX-License-Identifier: Apache-2.0
 *
 * Initial Qualcomm hanoip platform metadata. No MMIO, interrupt, timer,
 * memory-controller, or boot operations are implemented here.
 */
#include "platform.h"

static const struct lacika_platform_descriptor hanoip_platform = {
	.schema_version = 1,
	.manufacturer = "Motorola",
	.model = "Moto G60",
	.codename = "hanoip",
	.soc_vendor = "Qualcomm",
	.soc_name = "SM7150-AC",
	.gpu_name = "Adreno 618",
	.architecture = LACIKA_ARCHITECTURE_ARM64,
	.state = LACIKA_PLATFORM_STATE_RESEARCH
};

const struct lacika_platform_descriptor *
lacika_hanoip_platform_get(void)
{
	return &hanoip_platform;
}

static int
has_text(const char *value)
{
	return value != 0 && value[0] != '\0';
}

int
lacika_platform_descriptor_is_valid(
	const struct lacika_platform_descriptor *descriptor)
{
	if (descriptor == 0) {
		return 0;
	}

	if (descriptor->schema_version != 1 ||
	    !has_text(descriptor->manufacturer) ||
	    !has_text(descriptor->model) ||
	    !has_text(descriptor->codename) ||
	    !has_text(descriptor->soc_vendor) ||
	    !has_text(descriptor->soc_name) ||
	    !has_text(descriptor->gpu_name)) {
		return 0;
	}

	if (descriptor->architecture != LACIKA_ARCHITECTURE_ARM64 ||
	    descriptor->state != LACIKA_PLATFORM_STATE_RESEARCH) {
		return 0;
	}

	return 1;
}
