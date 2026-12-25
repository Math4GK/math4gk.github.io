# zensical-asymptote

A Python Markdown SuperFences formatter that compiles `asy` fenced code blocks
with Asymptote and embeds the resulting SVG directly in the generated HTML.

## Install

From the repository root, install the plugin in the same Python environment as
Zensical:

```sh
python -m pip install -e ./zensical-asymptote
```

The build environment must also have the Asymptote command-line compiler
(`asy`) installed. Text labels may require a TeX distribution.

## Configure

Register the `asy` custom fence under `[project.markdown_extensions]` in
`zensical.toml`:

```toml
pymdownx.superfences.custom_fences = [
  { name = "asy", class = "asymptote", format = "zensical_asymptote.extension.format_asymptote" },
]
```

Then use it in Markdown:

````markdown
```asy
size(5cm);
draw((0, 0)--(1, 1), blue);
```
````

The SVG is embedded inline, so no generated image URL or additional static-file
copy step is needed. Compiled SVGs are cached in
`.cache/zensical-asymptote` under the project directory by default.

## Environment options

| Variable | Default | Description |
| --- | --- | --- |
| `ZENSICAL_ASYMPTOTE_BINARY` | `asy` | Executable name or path |
| `ZENSICAL_ASYMPTOTE_CACHE_DIR` | `.cache/zensical-asymptote` | Compiled SVG cache directory |
| `ZENSICAL_ASYMPTOTE_TIMEOUT` | `60` | Compilation timeout in seconds |

Asymptote source is executed by the build environment. Only build projects
containing trusted Asymptote source.
