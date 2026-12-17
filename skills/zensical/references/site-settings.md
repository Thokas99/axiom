# Zensical site settings reference

All keys are for `zensical.toml`. In `mkdocs.yml` drop the `project.` prefix (`[project.theme]` → `theme:`).
Verified to build on zensical 0.1.6 unless marked "docs only".

## Contents
- Repository and edit links
- Logo, favicon, icons
- Fonts
- Language
- Header and announcement bar
- Footer: social links, copyright, generator notice
- Cookie consent
- Search
- Validation and strict mode
- Redirects
- Blog
- Tags
- Comments (Giscus)
- Instant previews and section index pages
- Pages that could not be fetched

## Repository and edit links

```toml
[project]
repo_url = "https://github.com/org/repo"
repo_name = "org/repo"
edit_uri = "edit/main/docs/"

[project.theme]
features = ["content.action.edit", "content.action.view"]

[project.theme.icon]
repo = "fontawesome/brands/github"
edit = "material/pencil"
view = "material/eye"
```

## Logo, favicon, icons

```toml
[project.theme]
logo = "images/logo.svg"     # file in docs_dir, or a bundled icon name like "lucide/book"
favicon = "images/favicon.png"

[project.theme.icon]
logo = "lucide/smile"        # alternative: icon instead of image
# also: menu, alternate, search, share, close, top, edit, view, repo,
#       admonition (table of type -> icon), tag, previous, next

[project.extra]
homepage = "https://example.org"   # where the logo links to
```

Bundled sets include `lucide/…`, `fontawesome/{brands,solid,regular}/…`, `material/…`, `octicons/…`, `simple/…`. In Markdown write `:fontawesome-brands-github:` (`/` → `-`).

Custom icons: put SVGs in `<custom_dir>/.icons/<set>/name.svg`, then (this means writing out the full extension block, see SKILL.md):

```toml
[project.markdown_extensions.pymdownx.emoji]
emoji_index = "zensical.extensions.emoji.twemoji"
emoji_generator = "zensical.extensions.emoji.to_svg"
options.custom_icons = ["overrides/.icons"]
```

## Fonts

```toml
[project.theme]
font.text = "Inter"            # Google Fonts name
font.code = "JetBrains Mono"
# font = false                 # no Google Fonts, system fonts (privacy / offline)
```

Self-hosted font: `@font-face` in an `extra_css` file, then set `:root { --md-text-font: "<font>"; }` (and `--md-code-font`). Set the variable, not `font-family`, to keep the fallback stack.

## Language

```toml
[project.theme]
language = "en"      # also drives search; MkDocs `lang` is not used
direction = "ltr"    # "rtl" normally inferred from language

[project.extra]
alternate = [
  { name = "English", link = "/en/", lang = "en" },
  { name = "Deutsch", link = "/de/", lang = "de" },
]
```

## Header and announcement bar

Features: `header.autohide`, `announce.dismiss`. The announcement bar is the `announce` block, empty by default:

```html
<!-- overrides/main.html -->
{% extends "base.html" %}
{% block announce %}New release out! <a href="changelog/">Read more</a>{% endblock %}
```

## Footer

```toml
[project]
copyright = "Copyright &copy; 2026 CEMLab"

[project.theme]
features = ["navigation.footer"]   # previous/next links

[[project.extra.social]]           # one block per link
icon = "fontawesome/brands/github" # must be a bundled icon, or the build fails
link = "https://github.com/org"
name = "GitHub"                    # optional title

[project.extra]
generator = false                  # hide "Made with Zensical"
```

## Cookie consent

```toml
[project.extra.consent]
title = "Cookie consent"
description = """We use cookies to measure how the docs are used."""
actions = ["accept", "reject", "manage"]

[project.extra.consent.cookies]
analytics.name = "Google Analytics"
analytics.checked = false
github = "GitHub"
```

Re-open the dialog with a link to `#__consent`, e.g. inside `copyright`.

## Search

Built in, client-side, works offline; no plugin entry needed. `search` / `material/search` entries only configure it.

```toml
[project.plugins.search]
enabled = true
separator = '[\s\-]+'   # JS regex used to split terms

[project.theme]
features = ["search.highlight"]
```

Exclude: page front matter `search: { exclude: true }`; a section with `## Heading { data-search-exclude }` (needs attr_list). Limitations: UI is English only; Material/MkDocs search options (Lunr `pipeline` etc.) are not supported.

## Validation and strict mode

```toml
[project]
strict = true          # same as `zensical build --strict`: exit 1 on any issue

[project.validation]
invalid_links = true          # default on
invalid_link_anchors = true   # default on
# validation = false under [project] turns all checks off
```

`unresolved_references`, `unresolved_footnotes`, `unused_*`, `shadowed_*` are deprecated; autorefs checks moved into `invalid_links`. Absolute links are rejected by design (they break when the site moves or goes offline); use relative links.

## Redirects

```toml
[project.plugins.redirects.redirect_maps]
"old.md" = "new.md"
"guide.md#configuration" = "reference/configuration.md"   # anchor redirects work too
"legacy.md" = "https://example.org/elsewhere"
```

Paths are relative to `docs_dir`. Chains are resolved and cycles rejected.

## Blog

Native port of the Material blog plugin; `blog` and `material/blog` entries both work, nothing extra to install.

```toml
[project.plugins.blog]
```

Layout: `docs/blog/index.md` and posts in `docs/blog/posts/`. Post front matter:

```yaml
---
date:
  created: 2026-09-22
  updated: 2026-09-24
draft: true
authors: [jane]
categories: [Release]
links:
  - Getting started: get-started.md
---
# Title

Excerpt…
<!-- more -->
Rest of post.
```

Authors go in `docs/blog/.authors.yml` (`authors: { jane: { name, description, avatar } }`). Other options (post_dir, post_url_format, excerpt separators…) follow the Material for MkDocs blog plugin docs. Custom Python callables in blog config need checking.

## Tags

```toml
[project.plugins.tags]

[project.extra.tags]          # tag -> identifier (alnum, -, _)
Rust = "rust"

[project.theme.icon.tag]
default = "lucide/hash"
rust = "simple/rust"
```

Pages use `tags: [Rust]` in front matter; `hide: [tags]` hides them. Tag listings use the Material tags plugin syntax.

## Comments (Giscus)

1. Install the Giscus GitHub App on a repo with Discussions; generate the `<script>` at giscus.app.
2. Override `overrides/partials/comments.html` and paste the script (the docs page has a snippet that switches Giscus to dark when the palette is `slate`).
3. Enable per page with front matter `comments: true`.

## Instant previews and section index pages

```toml
[[project.markdown_extensions.zensical.extensions.preview.configurations]]
targets.include = ["reference/*", "glossary.md"]   # pages that get hover previews
# sources.include / sources.exclude optional
```

Needs `site_url`; previews currently only appear on links to headers. Note this is an extension entry, so it switches off the default extension set (see SKILL.md).

`navigation.indexes`: put `index.md` (or `README.md`) first in a section's nav to make it the section page. Not compatible with `toc.integrate`.

## Pages that could not be fetched

Site analytics, offline usage and front matter pages returned errors when this reference was written. For those, fetch:
- https://zensical.org/docs/setup/site-analytics/
- https://zensical.org/docs/setup/offline-usage/
- https://zensical.org/docs/authoring/front-matter/
