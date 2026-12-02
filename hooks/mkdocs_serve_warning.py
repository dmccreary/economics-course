"""MkDocs-only hook: warn when this book is previewed with `mkdocs serve`.

This book is built and deployed with Zensical (see CLAUDE.md).
MkDocs renders it differently -- most visibly it does not rewrite relative
<iframe src> paths, so a MicroSim embedded with a relative path from a flat
(non-index.md) top-level page would show up as a broken frame in this
preview. This repo's own MicroSim pages live one directory per sim
(docs/sims/<id>/index.md) so the relative "main.html" path they use happens
to resolve the same way under either builder, but any future top-level page
embedding a sim by relative path would hit this gap.

Zensical does not run `hooks:` from mkdocs.yml, so this only ever runs under
MkDocs. The warning is emitted for `serve` only, never for `build`, so that
`mkdocs build --strict` (the authoritative check) still passes cleanly.
"""

import logging
import sys

log = logging.getLogger("mkdocs.hooks.serve-warning")

# One logical line per sentence group, no manual padding: in a terminal MkDocs'
# log formatter wraps each line to the window width and indents continuation
# lines itself, so hand-aligned text would end up double-indented.
MESSAGE = (
    "You are running `mkdocs serve`, but this book is built and deployed with "
    "Zensical.\n"
    "MkDocs renders it differently: it does not rewrite relative <iframe src> "
    "paths, so a MicroSim embedded by relative path from a flat top-level page "
    "could appear as a broken frame in this preview.\n"
    "Use `zensical serve` from the `zensical` conda env instead (see CLAUDE.md)."
)


def _subcommand():
    """The mkdocs subcommand actually typed: the first non-option argument."""
    return next((arg for arg in sys.argv[1:] if not arg.startswith("-")), None)


def on_startup(command, dirty):
    # `mkdocs serve --clean` reports command == "build", so also check argv.
    if command == "serve" or _subcommand() == "serve":
        log.warning(MESSAGE)
