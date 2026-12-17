# Zensical authoring reference

Markdown syntax for pages. All of it works with the default extension set (no `markdown_extensions` in config) unless noted.

## Admonitions

Types: note, abstract, info, tip, success, question, warning, failure, danger, bug, example, quote.

```markdown
!!! warning "Heads up"
    Indented four spaces.

!!! tip ""
    Empty title: no title bar or icon.

??? note "Collapsed by default"
    Needs pymdownx.details (default).

???+ note "Expanded, collapsible"
    ...

!!! info inline end "Sidebar"
    Floats right; declare it before the content it sits beside.

!!! note "Outer"
    Text.

    !!! tip "Nested"
        Indent four more spaces.
```

GitHub-style callouts (`> [!NOTE]`, any admonition type works) are **not** on by default. Enable them with the plugin entry, which turns on `pymdownx.quotes` with `callouts = true`:

```toml
[project.plugins.callouts]
```

Custom admonition types follow Material for MkDocs guidance; their CSS may need tweaks under the `modern` variant.

## Code blocks

Enable features: `content.code.copy`, `content.code.select`, `content.code.annotate`.

````markdown
``` py title="bubble_sort.py" linenums="1" hl_lines="2 3-5"
def bubble_sort(items):
    ...
```

``` toml
features = [
  "content.code.annotate", # (1)!
]
```

1. Annotation text, any Markdown. `(1)!` strips the comment marker.

``` { .yaml .no-copy }
per-block toggles: .copy .no-copy .select .no-select .annotate
```

``` text
.text disables highlighting but keeps the copy button
```
````

- `hl_lines` counts from 1 even when `linenums` starts elsewhere.
- Inline highlighting: `` `#!python range()` ``.
- Annotations inside strings: add selectors per language, e.g. `[project.extra.annotate]` `json = [".s2"]`.
- Embedding files: `--8<-- "path/to/file"` inside a fence needs `pymdownx.snippets`, which is **not** in the default set, so it means writing out the full extension block (scaffold from `zensical new`) and adding:

```toml
[project.markdown_extensions.pymdownx.snippets]
base_path = ["."]              # resolved from the working directory: run zensical from the project root
restrict_base_path = false     # only if including files outside base_path, e.g. "../examples/basic.rs"
```

  Prefer `base_path = [".", ".."]` plus a path without `../` over turning off `restrict_base_path`, when the layout allows it.

## Content tabs

```markdown
=== "Python"

    ```py
    print("hi")
    ```

=== "Rust"

    ```rust
    println!("hi");
    ```
```

`content.tabs.link` links tabs with the same label across the site.

## Grids and cards

Needs attr_list + md_in_html (both default).

```html
<div class="grid cards" markdown>

-   :lucide-rocket: __Get started__

    ---

    Install and build your first site.

    [:octicons-arrow-right-24: Quick start](get-started.md)

-   :fontawesome-brands-rust: __Rust API__

    ---

    Reference for the core crate.

</div>
```

Block syntax: a `<div class="grid" markdown>` where any block followed by `{ .card }` becomes a card. A plain `grid` div lays out arbitrary blocks (tabs, admonitions, code) side by side.

## Diagrams

Fenced ```` ```mermaid ```` blocks work by default. Flowcharts, sequence, state, class and ER diagrams pick up theme fonts and colors; other types (pie etc.) render unstyled.

## Math

`pymdownx.arithmatex` (generic) is on by default, but you still have to load a renderer:

- **MathJax**: `extra_javascript = ["javascripts/mathjax.js", "https://unpkg.com/mathjax@3/es5/tex-mml-chtml.js"]`, where `docs/javascripts/mathjax.js` sets `window.MathJax` (inline `\(...\)`, display `\[...\]`) and re-typesets on `document$.subscribe(...)` so instant navigation works.
- **KaTeX**: load `katex.min.js`, `contrib/auto-render.min.js` and `katex.min.css`, plus a small `docs/javascripts/katex.js` that calls `renderMathInElement` on `document$`.

Copy the exact snippets from https://zensical.org/docs/authoring/math/.

## Icons and emoji

`:smile:` for emoji; `:lucide-book:`, `:fontawesome-brands-github:`, `:material-clock-fast:`, `:octicons-arrow-right-24:`, `:simple-rust:` for icons. Add classes with attr_list: `:lucide-heart:{ .heart }`.

## Front matter (common keys)

```yaml
---
title: Page title (overrides first heading in nav/title)
description: Meta description
icon: lucide/book
hide: [navigation, toc, path, tags]
template: my_template.html
search:
  exclude: true
tags: [Rust]
comments: true
---
```

The full front matter list could not be fetched; check https://zensical.org/docs/authoring/front-matter/ for anything else (e.g. `status`, `subtitle`).
