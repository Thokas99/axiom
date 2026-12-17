---
name: zensical
description: Use when the user mentions Zensical or zensical.toml; sets up, themes, debugs or publishes a Zensical docs site; or wants to move an MkDocs or Material for MkDocs site (mkdocs.yml, mkdocs gh-deploy, mkdocs plugins) to Zensical, even if they only say "my mkdocs docs" or "the new Material thing".
---

# Zensical

Zensical is a static site generator (Rust + Python, on PyPI) built by the team behind Material for MkDocs. It reads `zensical.toml` or an existing `mkdocs.yml`, and most Material for MkDocs settings, Markdown extensions and plugins carry over.

Source of truth: https://zensical.org/docs/ . The project is pre-1.0 and moves fast. When a detail here doesn't match what the user sees, check the installed package (see Markdown extensions) or fetch the matching page under `https://zensical.org/docs/setup/` or `/docs/authoring/` instead of guessing from Material for MkDocs memory.

## Reference files

- `references/site-settings.md`: read when configuring repo/edit links, logo, icons, fonts, language, header/announcement, footer and social links, cookie consent, search, validation/strict, redirects, blog, tags, Giscus comments, instant previews.
- `references/authoring.md`: read when writing or fixing page content: admonitions and GitHub callouts, code blocks (titles, line highlights, annotations, snippets), content tabs, grids/cards, Mermaid, math (MathJax/KaTeX), icons/emoji, front matter.

## Install

Prefer a project venv or uv. uv's symlink link mode is not supported.

```bash
# pip
python3 -m venv .venv && source .venv/bin/activate && pip install zensical
# uv
uv add --dev zensical && uv run zensical serve
```

conda-forge has a package (community-maintained, not supported upstream). An official Docker image exists for previews/builds, not for hosting. No `cargo install`: it still needs Python because Markdown is rendered by Python Markdown inside the Rust runtime.

Upgrade: `pip install --upgrade --force-reinstall zensical` or `uv lock --upgrade-package zensical==<version>`. Check with `pip show zensical`. Pre-1.0, so minor releases can break things; read https://github.com/zensical/zensical/releases before upgrading.

## CLI

```bash
zensical new .          # scaffold in current dir
zensical serve          # live-reload preview, default localhost:8000 (dev_addr)
zensical serve -o -a 0.0.0.0:8001   # --open browser, --dev-addr; --external-origin URL for a proxy
zensical build          # static site into site_dir (default site/)
zensical build --clean  # -c: clear build cache first (use in CI)
zensical build --strict # -s: fail on validation warnings
zensical build -f path/to/zensical.toml   # --config-file
zensical <command> --help
```

Differences from `mkdocs`: no `--theme`, `--use-directory-urls`, `--site-dir` flags (set them in config), no `gh-deploy` (use CI, see below), no `get-deps` (declare deps in `pyproject.toml`).

`zensical new .` creates:

```
.github/workflows/docs.yml   # GitHub Pages workflow
docs/index.md
docs/markdown.md
zensical.toml
```

The scaffolded `zensical.toml` is the best reference config: it spells out every common theme feature (unused ones commented), the three-state light/dark/system palette, and the full default Markdown extension block including Mermaid. When a user's config is missing something, run `zensical new` in a temp dir and copy from it.

## zensical.toml essentials

Everything lives under `[project]`; theme under `[project.theme]`. `site_name` is the only required key. Set `site_url` unless building for offline use: instant navigation, instant previews and custom 404 pages need it.

```toml
[project]
site_name = "My project"
site_url = "https://example.org/my-project/"
site_description = "..."
site_author = "..."
copyright = "&copy; 2026 ..."
repo_url = "https://github.com/org/repo"
docs_dir = "docs"
site_dir = "site"
use_directory_urls = true          # default
dev_addr = "localhost:8000"        # default
watch = ["data.csv"]               # extra paths to watch; docs_dir + theme are automatic
extra_css = ["stylesheets/extra.css"]           # paths relative to docs_dir
extra_javascript = [{ path = "javascripts/extra.js", type = "module" }]

# Multiline glob lists (gitignore-style)
exclude_docs = """
/private/
*.tmp
"""
draft_docs = """
/drafts/
*.draft.md
"""
not_in_nav = """
/internal/
"""

nav = [
  { "Home" = "index.md" },
  { "Guide" = ["guide/index.md", "guide/install.md"] },
  { "GitHub" = "https://github.com/org/repo" },   # non-.md string = external link
]

[project.theme]
variant = "modern"        # or "classic" to keep the Material for MkDocs look
custom_dir = "overrides"  # relative to the config file
features = [
  "navigation.instant", "navigation.instant.prefetch", "navigation.instant.progress",
  "navigation.tabs", "navigation.tabs.sticky", "navigation.sections",
  "navigation.expand", "navigation.path", "navigation.prune", "navigation.indexes",
  "navigation.top", "navigation.tracking", "navigation.footer",
  "toc.follow", "toc.integrate", "header.autohide", "announce.dismiss", "search.highlight",
  "content.code.copy", "content.code.select", "content.code.annotate",
  "content.tabs.link", "content.tooltips", "content.footnote.tooltips",
  "content.action.edit", "content.action.view",   # edit/view need repo_url
]

[project.extra]
anything = "available to templates"
```

Front matter `hide: [navigation, toc, path]` hides those per page; `template: my_template.html` picks a custom template.

TOML pitfalls: keep all `[project]` keys above the first `[project.theme...]` table header, or they land in the wrong table. Use `[[...]]` (array of tables) for repeated blocks like palettes.

### Colors and light/dark toggle

```toml
[[project.theme.palette]]
media = "(prefers-color-scheme: light)"
scheme = "default"
primary = "indigo"
accent = "indigo"
toggle.icon = "lucide/sun"
toggle.name = "Switch to dark mode"

[[project.theme.palette]]
media = "(prefers-color-scheme: dark)"
scheme = "slate"
primary = "indigo"
accent = "indigo"
toggle.icon = "lucide/moon"
toggle.name = "Switch to light mode"
```

Add a first block with `media = "(prefers-color-scheme)"` and `toggle.icon = "lucide/sun-moon"` (no scheme) for a "follow system" state. Icons use the `lucide/` set in these examples.

## Markdown extensions

With no `markdown_extensions` in the config, Zensical enables a full default set: abbr, admonition, attr_list, def_list, footnotes, md_in_html, toc (permalink), and pymdownx arithmatex (generic), betterem, caret, details, emoji, highlight, inlinehilite, keys, magiclink, mark, smartsymbols, superfences **with the Mermaid fence**, tabbed (alternate_style), tasklist (custom_checkbox), tilde. So admonitions, content tabs, emoji and Mermaid all work with zero extension config.

**Defining any extension replaces the defaults** rather than adding to them. Symptom: after adding one extension (often a Mermaid fence copied from Material docs), `!!! note` renders as plain text and tabs break. Fixes, simplest first:

1. If the added block only re-creates a default (Mermaid is the usual case), delete it.
2. Otherwise copy the full default block (from a fresh `zensical new` scaffold, which writes it out) into the config and edit that.

Setting `markdown_extensions = {}` falls back to bare MkDocs defaults (meta, toc, tables, fenced_code).

The installed package is the ground truth for defaults and supported plugins, and beats both this skill and memory:

```bash
python -c "import zensical.config as c, pprint; pprint.pp(c.DEFAULT_MARKDOWN_EXTENSIONS)"
python -c "import zensical.config as c; print(sorted(c._PLUGIN_UNSUPPORTED_OPTIONS))"  # recognised plugins
```

Syntax:

```toml
[project.markdown_extensions.abbr]

[project.markdown_extensions.pymdownx.tabbed]
alternate_style = true

[project.markdown_extensions.pymdownx.emoji]
emoji_generator = "zensical.extensions.emoji.to_svg"
emoji_index = "zensical.extensions.emoji.twemoji"
```

Mermaid is on by default and its runtime loads only on pages that use it. Only when the user already has an explicit extension block does the fence need writing out:

```toml
[project.markdown_extensions.pymdownx.superfences]
custom_fences = [
  { name = "mermaid", class = "mermaid", format = "pymdownx.superfences.fence_code_format" },
]
```

Math via `pymdownx.arithmatex` (generic) needs a MathJax/KaTeX script in `extra_javascript`; check `/docs/authoring/math/` for the current snippet.

## Customization

- Extra CSS/JS: put files in `docs/`, list them in `extra_css` / `extra_javascript`. `.mjs` is detected as a module for plain-string entries; for `async` also set `type`.
- Overrides: files in `custom_dir` replace theme files of the same path (`overrides/partials/footer.html`). Extend `main.html`, not `base.html`:

```html
{% extends "base.html" %}
{% block extrahead %}{{ super() }}<meta name="x" content="y">{% endblock %}
```

Blocks: analytics, announce, config, container, content, extrahead, fonts, footer, header, hero, htmltitle, libs, outdated, scripts, site_meta, site_nav, styles, tabs.
- Templates render with **MiniJinja**, not Jinja2: no arbitrary Python calls in templates; use supported filters/tests. Overrides written for Material ≥ 9.6.18 usually work unchanged.

## Migrating from MkDocs / Material for MkDocs

Zensical reads `mkdocs.yml` directly, so the first step is just running `zensical build` in the existing project. Recommended flow:

1. Leave the current MkDocs deployment running.
2. `pip install zensical` and `zensical build` (or `serve`) against the existing `mkdocs.yml`.
3. Compare key pages, nav, search and customizations. Add `theme: variant: classic` if the user wants the old Material look.
4. Check every plugin against the list below. **Unlisted plugins are silently ignored**, so a missing feature after migration usually means an unsupported plugin, not a bug.
5. Switch local commands and CI only when output matches. Keep `mkdocs.yml`: upstream currently advises existing MkDocs projects not to convert to `zensical.toml` and promises conversion tooling before any format change.

Unsupported settings: `hooks`. Custom Jinja using Python calls must be rewritten for MiniJinja. Also expect: absolute links rejected (use relative links), symlinks followed only inside directories already in the build.

Plugin status (check https://zensical.org/docs/compatibility/mkdocs/plugins/ if unsure, it changes):

- Native, no extra install: api-autonav, autorefs, awesome-nav, blog, callouts, exclude, gh-admonitions, git-authors, git-revision-date-localized, glightbox, include-markdown, literate-nav, llmstxt, macros, markdownextradata, meta, meta-descriptions, minify, redirects, rss, social, table-reader, tags, offline, privacy.
- Different plugin name: audio → `mkdocs-audio`, autoapi → `mkdocs-autoapi`, nav-weight → `mkdocs-nav-weight`, video → `mkdocs-video`.
- Extra install: mkdocstrings (`pip install mkdocstrings-python`; sources outside the project aren't watched, `watch` ignored), markdown-exec (`markdown-exec[ansi]`), mike (Zensical fork, see Versioning below), optimize (JPEG native; PNG needs `pngquant` on `PATH`).
- Built in, no entry needed: search, section-index.
- Planned: git-committers.
- Unsupported: gen-files (use autoapi/api-autonav or generate before build), open-in-new-tab (add its JS via `extra_javascript`). awesome-pages isn't listed; suggest awesome-nav.

Versioning with mike: install the Zensical-maintained fork `pip install git+https://github.com/squidfunk/mike.git` (based on mike 2.2.0, transitional until native versioning), keep `extra: version: provider: mike`. Existing mike commands keep working.

## Publishing

- **GitHub Pages**: set Pages source to "GitHub Actions". Use the `.github/workflows/docs.yml` that `zensical new` generates; if the project predates it, run `zensical new` in a temp dir and copy that file rather than writing one from memory. It builds with `zensical build --clean` on pushes to main/master and needs `contents: read`, `pages: write`, `id-token: write`. Don't add CI caching for now (upstream advises against it while caching is reworked).
- **GitLab Pages**: `.gitlab-ci.yml` with a `pages` job on the default branch running `pip install zensical` and `zensical build --clean`, publishing `site` (GitLab defaults to `public`, so set the publish folder to `site` or set `site_dir = "public"`).
- Community guides exist for Azure Static Web Apps, Read the Docs and Codeberg Pages; link the user to https://zensical.org/docs/publish-your-site/ for those.

## Common mistakes

| Mistake | Fix |
|---|---|
| Adding a Mermaid / one-off extension block and losing admonitions, tabs, emoji | Delete the block (Mermaid is default) or write out the full default set |
| Assuming Zensical runs no MkDocs plugins | Most popular ones are reimplemented natively; check the list above |
| Expecting an error for an unsupported plugin | Unknown plugins are silently ignored; diff the output instead |
| Writing a Pages workflow from memory | Copy the one `zensical new` generates |
| `material.extensions.emoji` in config | Use `zensical.extensions.emoji.to_svg` / `.twemoji` |
| `[project]` keys placed after `[project.theme]` | Move them above the first sub-table header |
| `> [!NOTE]` callouts render as plain blockquotes | Add `[project.plugins.callouts]` (enables `pymdownx.quotes` callouts) |
| `--8<--` snippets not included | `pymdownx.snippets` isn't a default; write out the full extension block and add it |
| Adding instant previews / custom icons breaks admonitions | Those are extension entries too, so write out the full default block |
| Converting an existing `mkdocs.yml` to `zensical.toml` | Not recommended upstream yet; keep `mkdocs.yml` |

## Working habits

- Run `zensical build --strict` after config changes; it catches broken links and nav issues early.
- When editing an existing project, keep the config format it already uses (`mkdocs.yml` vs `zensical.toml`) unless the user asks to convert.
- Pin the version in `pyproject.toml` / requirements for reproducible CI; Zensical is pre-1.0 and changes often.
