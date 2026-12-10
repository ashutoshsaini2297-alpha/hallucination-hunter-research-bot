# Claim Audit Method for Healthcare Research Summaries

## Purpose and unit of analysis
Identify unsupported, distorted or unverifiable claims in AI-generated healthcare research briefs. A claim is a sentence or clause that can be checked; split compound sentences into atomic claims.

## Workflow
1. Freeze answer; record model/version, date, prompt and search setting.
2. Extract factual claims into claim_audit.csv.
3. Open each cited source and confirm it exists.
4. Check whether it supports the exact claim, population, setting, timeframe and number.
5. Seek primary or authoritative evidence where possible.
6. Record status and rationale; preserve the original output.
7. Obtain second-reviewer adjudication for disputed/high-impact claims when feasible.

## Status
Supported = direct support; partly supported = only part supported or overgeneralised; unsupported = no adequate evidence located; contradicted = reliable evidence conflicts; unverifiable = source inaccessible or insufficient.

## Risk
High: patient safety, clinical decisions, eligibility, legal or major financial impact. Moderate: material management or public communication risk. Low: limited-impact background detail.

## Reporting
Report total claims and counts/percentages by status, plus high-risk errors. These are descriptive audit measures, not model accuracy unless a validated reference set exists. Reviewer omissions and changing evidence are limitations.
