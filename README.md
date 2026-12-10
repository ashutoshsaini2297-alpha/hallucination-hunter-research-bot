# Hallucination Hunter: Healthcare Research Claim Auditor

**Course:** Prompt Engineering, AI & ML | MBA Healthcare, Chitkara Business School | Day 5  
**Author:** Ashutosh Saini

## Objective
Create a repeatable manual workflow to audit factual claims and citations in AI-generated healthcare research summaries.

## Contents
- `claim_audit_method.md`: claim extraction, source checking, status definitions and risk categories.
- `claim_audit.csv`: claim-level audit log to populate with actual generated claims.

## Demonstration workflow
Generate a short research answer, freeze the original text, split it into atomic factual claims, open every cited source, record whether it directly supports the claim, and classify risk. Preserve unsupported and contradicted claims in the audit rather than silently editing them away.

## Evidence status
The method and audit instrument are ready. No actual model output has been audited yet, so no hallucination rate or model accuracy is claimed.
