"""Hand-entered policy rates: loading, precedence in rates_short, and the quality checks."""

from datetime import date

import pandas as pd
import pytest

from fx_treasury_risk import config, db
from fx_treasury_risk.data import manual
from fx_treasury_risk.data.cache import SeriesCache
from fx_treasury_risk.data.quality import run_quality
from tests.conftest import MINI_CCYS, MINI_SPECS, MiniTruth

HEADER = "ccy,effective_date,rate_pct,verified_on,note\n"


def _write_manual(paths: config.Paths, *rows: str) -> None:
    path = paths.manual_policy_rates_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HEADER + "".join(f"{r}\n" for r in rows), encoding="utf-8")


def _cad_policy(paths: config.Paths, end: str, value: float = 0.48) -> None:
    """Cut the mini cache's BIS CAD policy rate so its last observation is ``end``."""
    days = pd.bdate_range("2016-12-01", end)
    SeriesCache(paths.cache_dir).write("bis", "D.CA", pd.Series(value, index=days), url="test://")


def _retrieved_on(paths: config.Paths, day: str) -> None:
    cache = SeriesCache(paths.cache_dir)
    entries = cache.manifest()
    for k, e in entries.items():
        entries[k] = type(e)(**{**e.__dict__, "retrieved_at": f"{day}T12:00:00+00:00"})
    cache._save_manifest(entries)


def _rates(paths: config.Paths) -> pd.DataFrame:
    con = db.build_database(paths)
    try:
        return con.execute("SELECT * FROM rates_short ORDER BY obs_date, ccy").df()
    finally:
        con.close()


def _cad(rates: pd.DataFrame, day: str) -> pd.Series:
    row: pd.Series = rates[(rates.ccy == "CAD") & (rates.obs_date == pd.Timestamp(day))].iloc[0]
    return row


# ---------------------------------------------------------------------------------------
# loader
# ---------------------------------------------------------------------------------------
def test_absent_file_means_no_entries(tmp_paths: config.Paths) -> None:
    df = manual.load_policy_rates(tmp_paths.manual_policy_rates_path)
    assert df.empty and list(df.columns) == manual.COLUMNS


def test_committed_file_loads() -> None:
    df = manual.load_policy_rates(config.Paths.from_env().manual_policy_rates_path)
    inr = df[df.ccy == "INR"].iloc[0]
    assert inr.rate_pct == 6.0 and inr.effective_date == pd.Timestamp("2026-12-04")


@pytest.mark.parametrize(
    ("row", "message"),
    [
        ("XYZ,2017-01-18,0.75,2017-01-30,x", "unknown currencies"),
        ("CAD,18/01/2017x,0.75,2017-01-30,x", "unparseable effective_date"),
        ("CAD,2017-01-18,abc,2017-01-30,x", "unparseable rate_pct"),
    ],
)
def test_malformed_rows_raise(tmp_paths: config.Paths, row: str, message: str) -> None:
    _write_manual(tmp_paths, row)
    with pytest.raises(ValueError, match=message):
        manual.load_policy_rates(tmp_paths.manual_policy_rates_path)


def test_duplicate_rows_raise(tmp_paths: config.Paths) -> None:
    _write_manual(tmp_paths, "CAD,2017-01-18,0.75,2017-01-30,a", "CAD,2017-01-18,0.5,2017-01-30,b")
    with pytest.raises(ValueError, match="duplicate"):
        manual.load_policy_rates(tmp_paths.manual_policy_rates_path)


# ---------------------------------------------------------------------------------------
# precedence in rates_short
# ---------------------------------------------------------------------------------------
def test_manual_rate_covers_a_lagging_primary(tmp_paths: config.Paths, mini: MiniTruth) -> None:
    _cad_policy(tmp_paths, "2017-01-10")  # BIS stops at 0.48, well inside the 120-day rule
    before = _rates(tmp_paths)
    _write_manual(tmp_paths, "CAD,2017-01-18,0.75,2017-01-30,test")
    after = _rates(tmp_paths)

    # before the effective date nothing changes, for any currency
    keep = after.obs_date < pd.Timestamp("2017-01-18")
    pd.testing.assert_frame_equal(
        after[keep].reset_index(drop=True),
        before[before.obs_date < pd.Timestamp("2017-01-18")].reset_index(drop=True),
    )
    assert not after.loc[keep, "is_manual"].any()

    on = _cad(after, "2017-01-18")
    assert on.rate_pct == 0.75 and on.source == "manual" and bool(on.is_manual)
    assert on.day_count == _cad(before, "2017-01-18").day_count  # the primary's day count
    assert not on.is_fallback
    last = _cad(after, "2017-01-31")
    assert last.rate_pct == 0.75 and bool(last.is_manual)
    # one day count per currency, as the policy backtest expects
    assert after.groupby("ccy").day_count.nunique().max() == 1
    # other currencies are untouched on every date
    other = after.ccy != "CAD"
    pd.testing.assert_frame_equal(
        after[other].reset_index(drop=True),
        before[before.ccy != "CAD"].reset_index(drop=True),
    )


def test_primary_takes_over_once_it_catches_up(tmp_paths: config.Paths, mini: MiniTruth) -> None:
    days = pd.bdate_range("2016-12-01", "2017-01-31")
    caught_up = pd.Series(0.48, index=days)
    caught_up[days >= "2017-01-18"] = 0.75
    SeriesCache(tmp_paths.cache_dir).write("bis", "D.CA", caught_up, url="test://")
    _write_manual(tmp_paths, "CAD,2017-01-18,0.75,2017-01-30,test")
    rates = _rates(tmp_paths)
    for day in ("2017-01-18", "2017-01-31"):
        r = _cad(rates, day)
        assert r.source == "bis" and not r.is_manual and r.rate_pct == 0.75


def test_manual_rate_older_than_the_primary_is_ignored(
    tmp_paths: config.Paths, mini: MiniTruth
) -> None:
    _write_manual(tmp_paths, "CAD,2017-01-05,0.9,2017-01-30,test")  # BIS runs to 01-31
    rates = _rates(tmp_paths)
    cad = rates[rates.ccy == "CAD"]
    assert (cad.source == "bis").all() and (cad.rate_pct == 0.48).all()


# ---------------------------------------------------------------------------------------
# quality
# ---------------------------------------------------------------------------------------
def _checks(paths: config.Paths, today: date = date(2017, 2, 3)):  # type: ignore[no-untyped-def]
    report = run_quality(paths, specs=MINI_SPECS, ccys=MINI_CCYS, today=today, write=False)
    return {c.name: c for c in report.checks}


def test_verified_manual_rate_lowers_staleness_to_warn(
    tmp_paths: config.Paths, mini: MiniTruth
) -> None:
    _cad_policy(tmp_paths, "2016-12-15")
    _retrieved_on(tmp_paths, "2017-02-01")  # 48 days after the last print, limit 45
    assert _checks(tmp_paths)["staleness"].status == "FAIL"

    _write_manual(tmp_paths, "CAD,2017-01-18,0.75,2017-01-30,test")
    checks = _checks(tmp_paths)
    stale = checks["staleness"]
    assert stale.status == "WARN", stale.summary
    assert stale.evidence is not None
    row = stale.evidence.set_index("series").loc["bis:D.CA"]
    assert row.level == "WARN" and "covered by manual 0.75% from 2017-01-18" in row.note
    assert checks["manual_rates"].status == "WARN"
    assert "1 in use" in checks["manual_rates"].summary


def test_unverified_manual_rate_still_fails(tmp_paths: config.Paths, mini: MiniTruth) -> None:
    _cad_policy(tmp_paths, "2016-12-15")
    _retrieved_on(tmp_paths, "2017-02-01")
    _write_manual(tmp_paths, "CAD,2017-01-18,0.75,2016-12-01,test")  # verified 62 days ago
    stale = _checks(tmp_paths)["staleness"]
    assert stale.status == "FAIL"
    assert stale.evidence is not None
    assert "re-verify" in stale.evidence.set_index("series").loc["bis:D.CA"].note


def test_manual_rate_contradicted_by_the_primary_fails(
    tmp_paths: config.Paths, mini: MiniTruth
) -> None:
    _write_manual(tmp_paths, "CAD,2017-01-18,0.75,2017-01-30,test")  # BIS says 0.48 that day
    check = _checks(tmp_paths)["manual_rates"]
    assert check.status == "FAIL"
    assert check.evidence is not None and "0.48%" in check.evidence.finding.iloc[0]


def test_superseded_manual_rate_warns(tmp_paths: config.Paths, mini: MiniTruth) -> None:
    _write_manual(tmp_paths, "CAD,2017-01-18,0.48,2017-01-30,test")
    check = _checks(tmp_paths)["manual_rates"]
    assert check.status == "WARN" and "can be removed" in check.evidence.finding.iloc[0]  # type: ignore[union-attr]


def test_manual_rate_without_a_primary_fails(tmp_paths: config.Paths, mini: MiniTruth) -> None:
    _write_manual(tmp_paths, "SGD,2017-01-18,3.0,2017-01-30,test")  # SGD has no policy rate
    assert _checks(tmp_paths)["manual_rates"].status == "FAIL"


def test_no_manual_file_passes(tmp_paths: config.Paths, mini: MiniTruth) -> None:
    assert _checks(tmp_paths)["manual_rates"].status == "PASS"


def test_malformed_manual_file_fails_and_skips_db_checks(
    tmp_paths: config.Paths, mini: MiniTruth
) -> None:
    _write_manual(tmp_paths, "XYZ,2017-01-18,0.75,2017-01-30,test")
    checks = _checks(tmp_paths)
    assert checks["manual_rates"].status == "FAIL"
    assert "reconciliation" not in checks
