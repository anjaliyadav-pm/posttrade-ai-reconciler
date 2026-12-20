import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from reconciler import SettlementInstruction, triage_settlement_break


def test_stp_clean_match():
    r = triage_settlement_break(SettlementInstruction("TX-1", "DE000A1B2C34", 1000, 1000, 100000, 100000, True, 180))
    assert r["route"] == "STP_AUTO_MATCH"
    assert r["requires_human_signoff"] is False


def test_critical_ssi_break_requires_hitl():
    r = triage_settlement_break(SettlementInstruction("TX-2", "DE000A1B2C34", 1000, 1000, 750000, 750000, False, 45))
    assert "SSI_MISMATCH" in r["breaks"]
    assert r["severity"] == "CRITICAL_T1_RISK"
    assert r["requires_human_signoff"] is True


def test_cash_tolerance_break():
    r = triage_settlement_break(SettlementInstruction("TX-3", "DE000A1B2C34", 500, 500, 50000, 50200, True, 120))
    assert "CASH_TOLERANCE_EXCEEDED" in r["breaks"]
    assert r["requires_human_signoff"] is True


if __name__ == "__main__":
    for fn in [test_stp_clean_match, test_critical_ssi_break_requires_hitl, test_cash_tolerance_break]:
        fn()
        print(f"PASS: {fn.__name__}")
    print("ALL POST-TRADE INVARIANTS PASSED.")
