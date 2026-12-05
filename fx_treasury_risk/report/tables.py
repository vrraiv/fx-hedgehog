"""Markdown rendering of DataFrames, shared by the quality, risk and backtest stages."""

from __future__ import annotations

import math
from collections.abc import Mapping
from datetime import date, datetime
from pathlib import Path

import numpy as np
import pandas as pd

from fx_treasury_risk.report.labels import readable as _readable


def fmt(v: object) -> str:
    """Compact scalar formatting for markdown cells."""
    if v is None or v is pd.NA:
        return ""
    if isinstance(v, bool | np.bool_):
        return "yes" if bool(v) else "no"
    if isinstance(v, float | np.floating):
        fv = float(v)
        if math.isnan(fv):
            return ""
        if fv != 0 and abs(fv) < 1e-3:
            return f"{fv:.3g}"
        text = f"{fv:,.2f}".rstrip("0").rstrip(".")
        return "0" if text == "-0" else text  # -0.0 and -0.004 both print as 0
    if isinstance(v, pd.Timestamp | datetime | date):
        return pd.Timestamp(v).date().isoformat()
    return str(v)


def fmt_fixed(v: object, decimals: int) -> str:
    """Fixed-decimal formatting of floats with thousands separators.

    ``-0.0`` prints as ``0.0``; integers and non-numbers fall back to :func:`fmt`, so a
    count in a fixed-decimal table still prints as a count.
    """
    if not isinstance(v, float | np.floating):
        return fmt(v)
    fv = float(v)
    if math.isnan(fv):
        return ""
    text = f"{fv:,.{decimals}f}"
    return text[1:] if text.startswith("-") and float(text.replace(",", "")) == 0 else text


def df_to_markdown(
    df: pd.DataFrame,
    index: bool = False,
    decimals: int | Mapping[str, int] | None = None,
    readable: bool = False,
) -> str:
    """Render a frame as a GitHub-flavoured markdown table.

    ``decimals`` fixes the number of decimals for numeric cells: one value for every
    column, or a mapping from column name to decimals (other columns use :func:`fmt`).
    Without it, numbers are printed compactly with trailing zeros stripped.

    ``readable`` replaces stored identifiers and column names with the display names in
    ``report/labels.py`` (``decimals`` is still keyed by the stored column names).
    """
    frame = df.reset_index() if index else df
    cols = [str(c) for c in frame.columns]
    if decimals is None:
        per_col: list[int | None] = [None] * len(cols)
    elif isinstance(decimals, int):
        per_col = [decimals] * len(cols)
    else:
        per_col = [decimals.get(c) for c in cols]
    if readable:
        frame = _readable(frame)
        cols = [str(c) for c in frame.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for row in frame.itertuples(index=False):
        cells = [
            fmt(v) if d is None else fmt_fixed(v, d) for v, d in zip(row, per_col, strict=True)
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def write_markdown(path: Path, title: str, sections: list[tuple[str, str]]) -> None:
    """Write ``# title`` followed by ``## heading`` / body pairs."""
    path.parent.mkdir(parents=True, exist_ok=True)
    parts = [f"# {title}", ""]
    for heading, body in sections:
        parts += [f"## {heading}", "", body, ""]
    # newline="\n": the committed reports must be byte-identical on every platform
    path.write_text("\n".join(parts), encoding="utf-8", newline="\n")
