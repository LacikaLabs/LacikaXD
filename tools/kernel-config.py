#!/usr/bin/env python3
"""Generate a validated LacikaXD research manifest (not an XNU build config)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PROFILE = PROJECT_ROOT / "configs" / "hanoip.json"
UPSTREAM_MANIFEST = PROJECT_ROOT / "xnu" / "upstream.json"
VALID_COMPONENT_STATES = {"research", "not_implemented", "disabled"}


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except OSError as error:
        raise ValueError(f"cannot read {path}: {error}") from error
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid JSON in {path}: {error}") from error
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def validate(profile: dict[str, Any], upstream: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    if profile.get("schema_version") != 1:
        errors.append("schema_version must be 1")

    for key in ("profile_id", "description"):
        if not isinstance(profile.get(key), str) or not profile[key].strip():
            errors.append(f"{key} must be a non-empty string")

    target = profile.get("target")
    if not isinstance(target, dict):
        errors.append("target must be an object")
        target = {}

    expected_target = {
        "manufacturer": "Motorola",
        "model": "Moto G60",
        "codename": "hanoip",
        "soc": "SM7150-AC",
        "architecture": "arm64",
    }
    for key, expected in expected_target.items():
        if target.get(key) != expected:
            errors.append(f"target.{key} must be {expected!r}")

    selected_upstream = profile.get("upstream")
    if not isinstance(selected_upstream, dict):
        errors.append("upstream must be an object")
    else:
        actual = upstream.get("upstream", {})
        if selected_upstream.get("expected_tag") != actual.get("tag"):
            errors.append("profile XNU tag does not match xnu/upstream.json")
        if selected_upstream.get("manifest") != "../xnu/upstream.json":
            errors.append("upstream.manifest must point to ../xnu/upstream.json")

    platform = profile.get("platform")
    if not isinstance(platform, dict):
        errors.append("platform must be an object")
    else:
        required_platform_states = (
            "boot_state",
            "platform_expert",
            "device_tree_integration",
            "interrupt_controller",
            "timer_support",
            "memory_map",
        )
        for key in required_platform_states:
            if platform.get(key) not in VALID_COMPONENT_STATES:
                errors.append(f"platform.{key} has an unsupported or missing state")

    components = profile.get("components")
    if not isinstance(components, list) or not components:
        errors.append("components must be a non-empty array")
    else:
        seen: set[str] = set()
        for index, component in enumerate(components):
            if not isinstance(component, dict):
                errors.append(f"components[{index}] must be an object")
                continue
            name = component.get("name")
            if not isinstance(name, str) or not name.strip():
                errors.append(f"components[{index}].name must be a non-empty string")
            elif name in seen:
                errors.append(f"duplicate component name: {name}")
            else:
                seen.add(name)
            if component.get("status") not in VALID_COMPONENT_STATES:
                errors.append(f"components[{index}].status is invalid")
            if not isinstance(component.get("evidence"), str):
                errors.append(f"components[{index}].evidence must be a string")

    # This first generator deliberately does not translate profile metadata into
    # XNU CONFIG_* options. Such mappings need source-level evidence and tests.
    if profile.get("xnu_build_options") != []:
        errors.append("xnu_build_options must remain empty until mappings are verified")

    return errors


def generate(profile: dict[str, Any], upstream: dict[str, Any]) -> dict[str, Any]:
    errors = validate(profile, upstream)
    if errors:
        raise ValueError("\n".join(errors))

    pinned = upstream["upstream"]
    return {
        "format": "lacikaxd-kernel-research-config",
        "format_version": 1,
        "profile_id": profile["profile_id"],
        "description": profile["description"],
        "source": {
            "repository": pinned["repository"],
            "tag": pinned["tag"],
            "commit": pinned["commit"],
        },
        "target": profile["target"],
        "platform": profile["platform"],
        "components": profile["components"],
        "xnu_build_configuration": {
            "generated": False,
            "options": [],
            "reason": (
                "No XNU build options are emitted until each option is traced "
                "to the pinned upstream source and validated."
            ),
        },
        "limitations": [
            "Research manifest only; this is not an Apple XNU config file.",
            "No kernel binary is produced.",
            "No bootability or Moto G60 compatibility is implied.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate and generate a LacikaXD kernel research configuration."
    )
    parser.add_argument("--profile", type=Path, default=DEFAULT_PROFILE)
    parser.add_argument(
        "--output",
        type=Path,
        help="Write JSON to this path; omit to print it to standard output.",
    )
    args = parser.parse_args()

    try:
        profile = read_json(args.profile)
        upstream = read_json(UPSTREAM_MANIFEST)
        result = generate(profile, upstream)
        rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
            print(f"Generated research configuration: {args.output}")
        else:
            sys.stdout.write(rendered)
    except (ValueError, KeyError, TypeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
