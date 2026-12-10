# Hermes Verification Enforcer

Request a final engineering verification pass after code edits, including visual checks when relevant.

## Purpose and use cases

Use the native pre_verify hook to request one additional verification pass for coding turns that changed files. Encourage actual tests, diff review and visual inspection without introducing an independent model judge.

Typical use cases:

- Remind an agent to run the relevant regression tests after a code change.
- Request browser or renderer inspection after a frontend edit when available.
- Require the final report to distinguish checks performed from limitations or pre-existing failures.

## Installation

Requires [Hermes Agent](https://github.com/NousResearch/hermes-agent) 1.0 with the native plugin manager.

```bash
hermes plugins install isyuricunha/hermes-verification-enforcer --enable
hermes plugins doctor verification-enforcer --ci
```

## Migrating an existing installation

The installed plugin ID is now `verification-enforcer`. Existing installations using `ella-verification-enforcer` must be migrated explicitly: the native Git updater does not rename non-catalog installations. Back up any plugin-local files, state and configuration first. Stop or disable the old instance using the native plugin manager, migrate its configuration entry and state to the new ID, and install the new name with the instructions above. Do not enable both names at once. Preserve existing state and permissions; do not use a forced reinstall to overwrite a different plugin.

## Update and removal

```bash
hermes plugins update verification-enforcer
hermes plugins disable verification-enforcer
```

Use the activation information printed by Hermes. Start a new session when required; restart an existing gateway only when idle if Hermes reports that it is necessary.

## Verification

Run `hermes --run-module unittest discover -s . -p test_compat.py` with Hermes 1.0 installed. Review the plugin and its permissions before enabling it.

## Releases

[![CI](https://github.com/isyuricunha/hermes-verification-enforcer/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/isyuricunha/hermes-verification-enforcer/actions/workflows/test.yml) [![Release](https://img.shields.io/github/v/release/isyuricunha/hermes-verification-enforcer)](https://github.com/isyuricunha/hermes-verification-enforcer/releases)

CI runs offline regression tests against a pinned Hermes runtime. Semantic Release maintains version stamps and the changelog after successful tests on `main`. Releases do not deploy to a running agent.
