/*
 * Copyright (c) 2026 LacikaLabs
 * SPDX-License-Identifier: Apache-2.0
 *
 * Original, host-testable platform descriptor. It does not initialize
 * hardware and is not yet wired into XNU.
 */
#ifndef LACIKA_QUALCOMM_HANOIP_PLATFORM_H
#define LACIKA_QUALCOMM_HANOIP_PLATFORM_H

#ifdef __cplusplus
extern "C" {
#endif

enum lacika_architecture {
	LACIKA_ARCHITECTURE_ARM64 = 1
};

enum lacika_platform_state {
	LACIKA_PLATFORM_STATE_RESEARCH = 0
};

struct lacika_platform_descriptor {
	unsigned int schema_version;
	const char *manufacturer;
	const char *model;
	const char *codename;
	const char *soc_vendor;
	const char *soc_name;
	const char *gpu_name;
	enum lacika_architecture architecture;
	enum lacika_platform_state state;
};

/* Return immutable identity metadata for the Moto G60 research target. */
const struct lacika_platform_descriptor *
lacika_hanoip_platform_get(void);

/* Metadata sanity check only; this is not a hardware compatibility test. */
int
lacika_platform_descriptor_is_valid(
	const struct lacika_platform_descriptor *descriptor);

#ifdef __cplusplus
}
#endif

#endif /* LACIKA_QUALCOMM_HANOIP_PLATFORM_H */
