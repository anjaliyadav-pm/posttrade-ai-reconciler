from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class SettlementInstruction:
    instruction_id: str
    isin: str
    quantity: int
    counterparty_quantity: int
    cash_eur: float
    counterparty_cash_eur: float
    ssi_match: bool
    cutoff_minutes_left: int


def triage_settlement_break(inst: SettlementInstruction) -> Dict[str, Any]:
    breaks = []
    if not inst.ssi_match:
        breaks.append("SSI_MISMATCH")
    if inst.quantity != inst.counterparty_quantity:
        breaks.append("QUANTITY_DISCREPANCY")
    if abs(inst.cash_eur - inst.counterparty_cash_eur) > 25.0:
        breaks.append("CASH_TOLERANCE_EXCEEDED")

    if not breaks:
        return {
            "instruction_id": inst.instruction_id,
            "route": "STP_AUTO_MATCH",
            "breaks": [],
            "severity": "NONE",
            "requires_human_signoff": False,
        }

    severity = "CRITICAL_T1_RISK" if inst.cutoff_minutes_left <= 60 or inst.cash_eur >= 500000 else "STANDARD"
    return {
        "instruction_id": inst.instruction_id,
        "route": "AI_TRIAGE_DRAFT_WITH_HITL",
        "breaks": breaks,
        "severity": severity,
        "requires_human_signoff": True,
    }
