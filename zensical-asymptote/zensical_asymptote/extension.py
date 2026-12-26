"""SuperFences formatter for compiling Asymptote source into inline SVG."""

import hashlib
import os
import subprocess
import tempfile
from pathlib import Path

from pymdownx.superfences import (  # pyright: ignore[reportMissingImports]
    SuperFencesException,
)

_CACHE_VERSION = "1"
_DEFAULT_TIMEOUT = 5
_ALIGNMENTS = {"left", "center", "right"}


class AsymptoteError(SuperFencesException):
    """A build error raised while rendering an Asymptote fence."""


def validate_asymptote_options(language, inputs, options, attrs, md):
    """Validate sizing and alignment options for an Asymptote fence."""
    del language, attrs, md
    for key, value in inputs.items():
        if key == "align":
            if value not in _ALIGNMENTS:
                raise AsymptoteError(
                    "Asymptote align must be 'left', 'center', or 'right'."
                )
        elif key == "timeout":
            if not value.isdigit() or int(value) <= 0:
                raise AsymptoteError(
                    "Asymptote timeout must be a positive integer."
                )
        else:
            raise AsymptoteError(f"Unknown Asymptote fence option {key!r}.")
        options[key] = value
    return True


def _settings() -> tuple[str, Path, int]:
    binary = os.environ.get("ZENSICAL_ASYMPTOTE_BINARY", "asy")
    cache_dir = Path(
        os.environ.get(
            "ZENSICAL_ASYMPTOTE_CACHE_DIR",
            str(Path.cwd() / ".cache" / "zensical-asymptote"),
        )
    ).resolve()
    try:
        timeout = int(os.environ.get("ZENSICAL_ASYMPTOTE_TIMEOUT", _DEFAULT_TIMEOUT))
    except ValueError as error:
        raise AsymptoteError(
            "ZENSICAL_ASYMPTOTE_TIMEOUT must be a positive integer"
        ) from error
    if timeout <= 0:
        raise AsymptoteError("ZENSICAL_ASYMPTOTE_TIMEOUT must be a positive integer")
    if not binary:
        raise AsymptoteError("ZENSICAL_ASYMPTOTE_BINARY must not be empty")
    return binary, cache_dir, timeout


def _compile_svg(source: str, output_path: Path, binary: str, timeout: int) -> None:
    try:
        with tempfile.TemporaryDirectory(
            prefix="compile-", dir=output_path.parent
        ) as temp_dir:
            source_path = Path(temp_dir) / "figure.asy"
            output_stem = Path(temp_dir) / "figure"
            svg_path = output_stem.with_suffix(".svg")
            source_path.write_text(source, encoding="utf-8")
            try:
                subprocess.run(
                    [
                        binary,
                        "-noV",
                        "-f",
                        "svg",
                        "-o",
                        str(output_stem),
                        str(source_path),
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                )
            except FileNotFoundError as error:
                raise AsymptoteError(
                    f"Could not find Asymptote executable {binary!r}; install "
                    "Asymptote or set ZENSICAL_ASYMPTOTE_BINARY."
                ) from error
            except subprocess.TimeoutExpired as error:
                raise AsymptoteError(
                    f"Asymptote compilation exceeded the {timeout}-second timeout."
                ) from error
            except subprocess.CalledProcessError as error:
                detail = error.stderr.strip() or error.stdout.strip() or str(error)
                raise AsymptoteError(
                    f"Asymptote compilation failed:\n{detail}"
                ) from error
            if not svg_path.is_file():
                raise AsymptoteError(
                    "Asymptote completed without producing an SVG file."
                )
            os.replace(svg_path, output_path)
    except AsymptoteError:
        raise
    except OSError as error:
        raise AsymptoteError(
            f"Could not read or write Asymptote build files: {error}"
        ) from error


def format_asymptote(source, language, class_name, options, md, **kwargs):
    """Compile an ``asy`` SuperFences block and return its SVG markup."""
    del language, class_name, md, kwargs
    binary, cache_dir, timeout = _settings()
    try:
        cache_dir.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        raise AsymptoteError(
            f"Could not create SVG cache directory: {error}"
        ) from error

    timeout = int(options.get("timeout", timeout))
    cache_key = hashlib.sha256(
        f"{_CACHE_VERSION}\0{binary}\0{source}".encode()
    ).hexdigest()
    svg_path = cache_dir / f"{cache_key}.svg"
    if not svg_path.is_file():
        _compile_svg(source, svg_path, binary, timeout)

    try:
        svg = svg_path.read_text(encoding="utf-8")
    except OSError as error:
        raise AsymptoteError(f"Could not read cached SVG: {error}") from error
    alignment_style = (
        f' style="text-align: {options["align"]}"' if "align" in options else ""
    )
    return (
        f'<div class="asymptote-figure" role="img"{alignment_style} '
        f'aria-label="Asymptote figure">{svg}</div>'
    )
