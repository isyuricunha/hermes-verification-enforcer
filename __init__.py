"""Verification enforcer for Hermes."""

import os

# Files whose change has a visual result. Anything matching forces the Visual Gate.
_VISUAL_EXTS = (
    ".css", ".scss", ".sass", ".less", ".styl",
    ".tsx", ".jsx", ".vue", ".svelte", ".astro",
    ".html", ".htm", ".mdx", ".tmpl", ".liquid", ".hbs", ".ejs", ".njk",
    ".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif", ".ico",
    ".gd", ".tscn", ".tres",
)
_VISUAL_DIR_HINTS = ("/styles/", "/components/", "/public/", "/assets/", "/templates/", "/themes/")


def _visual_paths(changed_paths):
    hits = []
    for p in changed_paths:
        s = str(p)
        low = s.lower()
        if low.endswith(_VISUAL_EXTS) or any(h in low for h in _VISUAL_DIR_HINTS):
            hits.append(os.path.basename(s) or s)
    return hits


def _pre_verify(coding=False, attempt=0, changed_paths=None, *, reminders=None, **kwargs):
    # pre_verify only matters for coding turns with edited files.
    if not coding:
        return None
    if not changed_paths:
        return None

    # One-shot per turn. Hermes itself bounds total verification nudges too.
    if attempt:
        return None

    changed = ", ".join(str(p) for p in changed_paths[:20])
    if len(changed_paths) > 20:
        changed += f", ... (+{len(changed_paths)-20} more)"

    message = (
        "Verify the changed files before finishing. Inspect the final diff, run "
        "appropriate project checks and tests, and distinguish new failures from "
        "pre-existing problems. Review non-trivial changes. "
    )
    if reminders:
        message = reminders["general"]
    visual = _visual_paths(changed_paths)
    if visual:
        shown = ", ".join(visual[:8]) + (f" (+{len(visual)-8} more)" if len(visual) > 8 else "")
        if reminders:
            message += reminders["visual"].replace("{files}", shown)
        else:
            message += (
                "Visual changes detected (" + shown + "): exercise the affected interface "
                "in a browser or renderer when available and inspect the result. "
            )
    if reminders:
        message += reminders["closing"] + changed
    else:
        message += ("Report the checks actually performed, observed results, and any "
                    "limitations. Changed paths: " + changed)

    return {"action": "continue", "message": message}


def register(ctx):
    reminders = ctx.get_config("reminders", None)
    if not isinstance(reminders, dict) or not all(
        isinstance(reminders.get(key), str) and reminders[key].strip()
        for key in ("general", "visual", "closing")
    ) or "{files}" not in reminders["visual"]:
        reminders = None

    def verify(coding=False, attempt=0, changed_paths=None, **kwargs):
        return _pre_verify(coding, attempt, changed_paths, reminders=reminders)

    ctx.register_hook("pre_verify", verify)
