# Post-Trade Digital Securities AI Exception & Reconciliation Lab

[![Post-Trade CI](https://github.com/anjaliyadav-pm/posttrade-ai-reconciler/actions/workflows/posttrade-ci.yml/badge.svg)](https://github.com/anjaliyadav-pm/posttrade-ai-reconciler/actions/workflows/posttrade-ci.yml)

Simulates an **EU Post-Trade & Digital Securities** settlement exception triage and issuance workflow (T+1 readiness), combining deterministic matching rules with LLM-assisted root-cause drafting and mandatory Human-in-the-Loop (HITL) sign-off for irreversible settlement instructions.

🚀 **[Launch Interactive Post-Trade Triage Simulator ↗](https://anjaliyadav-pm.github.io/posttrade-ai-reconciler/)**

## 1. Problem & Target User
Post-trade operations teams managing EU digital securities issuance and CSD reconciliation face strict T+1 settlement windows and regulatory reporting rules (CSDR, DORA). Manual exception triage slows issuance and raises settlement-fail penalties.

## 2. Architecture Decision Record (Deterministic vs. AI)
- **Deterministic Engine:** Exact ISIN/SSI/Quantity/Cash-amount reconciliation, duplicate-instruction idempotency checks, and settlement-cutoff SLA timers.
- **AI Assistance Layer:** Classifies unstructured counterparty emails/MT548 rejection narratives, suggests probable root causes, and drafts counterparty resolution messages for human approval.

## 3. Run Locally

```bash
python3 tests/test_reconciler.py
```

> **Disclaimer:** All repositories in this portfolio are independent personal reference labs built on personal hardware using **100% synthetic data**. Domain workflows (Enterprise ERP, Post-Trade Digital Securities, Retail WealthTech) and regulatory control mappings (EU AI Act, DORA, SoD) are educational demonstrators only and do not represent proprietary systems, formal certifications, or any current or former employer.
