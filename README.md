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

## Local preferences

Set `plugins.entries.verification-enforcer.settings.reminders` to a mapping containing `general`, `visual` (include `{files}`) and `closing`. Provide spaces between parts. Hermes appends the changed paths after the closing text. Incomplete settings retain the defaults. The host verification budget still applies. Reload plugins after editing these settings.

## Release automation

After the test jobs pass on `main`, the workflow runs `@semantic-release/core` with locked dependencies under `release/`. Conventional Commits determine the next stable version. A release updates the version stamps and changelog, then verifies the Git tag and GitHub release. CI and documentation changes alone do not require a version bump.

Run `node --test release/manifest.test.mjs` from the checkout root with Node.js 26 to check version handling without publishing. After a release, fast-forward a clean development checkout with `git pull --ff-only`. Update the installed plugin separately with `hermes plugins update verification-enforcer`.

If publication stops after a version commit, compare the tested commit, changelog, tag, Git notes and GitHub release before retrying. Restore only missing artifacts from the verified release commit. Never move a published tag.
