"""Hand-entered central bank policy rates (``data/manual/policy_rates.csv``).

The BIS policy-rate series can lag a central bank decision by weeks. When a rate has
changed and the BIS series has not caught up, the new rate is entered here by hand so the
forwards are priced off the rate actually in force. Each row is one decision:

* ``ccy`` - currency whose policy rate changed;
* ``effective_date`` - first day the new rate applies;
* ``rate_pct`` - the new rate in percent (same unit as the BIS series);
* ``verified_on`` - when someone last confirmed the rate is still in force; the
  staleness check accepts the manual row only while this is recent;
* ``note`` - where the number came from.

``sql/100_rates_short.sql`` uses a manual row only while its effective date is later than
the primary series' latest observation, so the primary takes over again once it catches
up. The file lives outside ``data/cache/`` so ``fxrisk fetch --refresh`` never touches it.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from fx_treasury_risk import config

COLUMNS = ["ccy", "effective_date", "rate_pct", "verified_on", "note"]
_CCYS = {config.REPORTING_CCY, *config.EXPOSURE_CCYS}


def empty_frame() -> pd.DataFrame:
    """A frame with the manual-rate columns and dtypes but no rows."""
    return pd.DataFrame(
        {
            "ccy": pd.Series(dtype="object"),
            "effective_date": pd.Series(dtype="datetime64[ns]"),
            "rate_pct": pd.Series(dtype="float64"),
            "verified_on": pd.Series(dtype="datetime64[ns]"),
            "note": pd.Series(dtype="object"),
        }
    )


def load_policy_rates(path: Path) -> pd.DataFrame:
    """Read and validate the manual policy-rate file; an absent file means no entries.

    Raises
    ------
    ValueError
        If the file is malformed: wrong columns, unparseable dates or rates, an unknown
        currency, or two rows for the same currency and effective date.
    """
    if not path.exists():
        return empty_frame()
    raw = pd.read_csv(path, dtype=str, keep_default_na=False)
    if list(raw.columns) != COLUMNS:
        raise ValueError(f"{path}: columns must be {COLUMNS}, found {list(raw.columns)}")
    if raw.empty:
        return empty_frame()
    df = pd.DataFrame(
        {
            "ccy": raw["ccy"].str.strip().str.upper(),
            "effective_date": pd.to_datetime(raw["effective_date"], errors="coerce"),
            "rate_pct": pd.to_numeric(raw["rate_pct"], errors="coerce"),
            "verified_on": pd.to_datetime(raw["verified_on"], errors="coerce"),
            "note": raw["note"],
        }
    )
    problems: list[str] = []
    unknown = sorted(set(df["ccy"]) - _CCYS)
    if unknown:
        problems.append(f"unknown currencies {unknown}")
    for col in ("effective_date", "rate_pct", "verified_on"):
        if df[col].isna().any():
            rows = [i + 2 for i in df.index[df[col].isna()]]  # +2: header, 1-based lines
            problems.append(f"unparseable {col} on line(s) {rows}")
    if df.duplicated(["ccy", "effective_date"]).any():
        problems.append("duplicate (ccy, effective_date) rows")
    if problems:
        raise ValueError(f"{path}: " + "; ".join(problems))
    return df.sort_values(["ccy", "effective_date"]).reset_index(drop=True)
