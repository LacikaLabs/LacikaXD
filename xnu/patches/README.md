# LacikaXD XNU patches

This directory is reserved for **original LacikaXD-authored patches** against the pinned Apple XNU baseline.

## Current state

There are currently no LacikaXD kernel patches in this directory. The existence of this directory is not evidence of a kernel modification or a working port.

## Patch rules

1. Keep the pristine Apple source checkout outside this repository.
2. Create changes against the exact source tag and commit in [../upstream.json](../upstream.json).
3. Store each reviewed change as a unified diff with a numbered name, for example `0001-hanoip-platform-foundation.patch`.
4. Add a short purpose, affected upstream paths, test evidence, and known limitations to each patch description.
5. Preserve Apple copyright notices and all applicable upstream license terms.
6. Never label a patch as hardware support unless its implementation and tests actually establish that support.
7. Do not apply patches automatically as part of the read-only source audit.

## Future patch series

When the first real patch exists, add a `series.txt` file listing patch filenames in application order. Until then, no patch series is defined.
