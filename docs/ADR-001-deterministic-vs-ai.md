# ADR-001: Deterministic Matching vs. AI Triage in Post-Trade Reconciliation

- **Status:** Accepted
- **Context:** T+1 digital securities settlement requires 100% deterministic ledger accuracy alongside rapid resolution of unstructured counterparty exceptions.
- **Decision:** Keep all numerical/ISIN/SSI matching and settlement posting strictly deterministic. Restrict LLM usage to unstructured rejection-text classification and draft counterparty outreach, gated behind mandatory operations sign-off.
- **Consequences:** Eliminates hallucinated settlement instructions while targeting a ~20% reduction in manual exception-handling time.
