/*
 * Copyright (c) 2026 LacikaLabs
 * SPDX-License-Identifier: Apache-2.0
 */
#include <assert.h>
#include <string.h>

#include "platform.h"

int
main(void)
{
	const struct lacika_platform_descriptor *platform;
	struct lacika_platform_descriptor invalid;

	platform = lacika_hanoip_platform_get();

	assert(platform != 0);
	assert(lacika_platform_descriptor_is_valid(platform));
	assert(strcmp(platform->manufacturer, "Motorola") == 0);
	assert(strcmp(platform->model, "Moto G60") == 0);
	assert(strcmp(platform->codename, "hanoip") == 0);
	assert(strcmp(platform->soc_vendor, "Qualcomm") == 0);
	assert(strcmp(platform->soc_name, "SM7150-AC") == 0);
	assert(strcmp(platform->gpu_name, "Adreno 618") == 0);
	assert(platform->architecture == LACIKA_ARCHITECTURE_ARM64);
	assert(platform->state == LACIKA_PLATFORM_STATE_RESEARCH);

	assert(!lacika_platform_descriptor_is_valid(0));

	invalid = *platform;
	invalid.schema_version = 99;
	assert(!lacika_platform_descriptor_is_valid(&invalid));

	invalid = *platform;
	invalid.codename = "";
	assert(!lacika_platform_descriptor_is_valid(&invalid));

	invalid = *platform;
	invalid.architecture = 0;
	assert(!lacika_platform_descriptor_is_valid(&invalid));

	return 0;
}
