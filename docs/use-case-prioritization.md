# Use Case Prioritization Matrix

Not all AI migration candidates are equal. This framework helps you score and rank them to find the best starting point.

## Scoring Dimensions

Rate each candidate use case on a 1-5 scale for each dimension:

### Business Impact (weight: 30%)
- **Revenue impact**: How much revenue does this process touch?
- **Cost reduction**: How much could AI reduce operational costs?
- **Speed improvement**: How much faster could the process run?
- **Quality improvement**: How much better could outcomes be?

### Technical Feasibility (weight: 25%)
- **Data availability**: Is training/inference data readily available?
- **Problem maturity**: Is this a well-understood AI problem (classification, NLP, etc.)?
- **Integration complexity**: How many systems need to connect?
- **Latency requirements**: Can AI meet the response time needs?

### Risk (weight: 20%, inverse scoring — lower risk = higher score)
- **Failure impact**: What happens if the AI system is wrong?
- **Regulatory exposure**: Are there compliance requirements?
- **Data sensitivity**: Does the process handle PII or financial data?
- **Reversibility**: How easy is it to roll back?

### Organizational Fit (weight: 25%)
- **Stakeholder buy-in**: Do process owners support the change?
- **Team capability**: Does the team have the skills needed?
- **Change magnitude**: How disruptive is the workflow change?
- **Strategic alignment**: Does this support company AI strategy?

## Example Scoring

| Use Case | Business Impact | Feasibility | Risk (inv) | Org Fit | **Weighted** |
|----------|----------------|-------------|------------|---------|-------------|
| Customer support triage | 4 | 5 | 4 | 4 | **4.25** |
| Fraud detection | 5 | 3 | 2 | 3 | **3.35** |
| Report generation | 3 | 4 | 5 | 5 | **4.10** |
| Pricing optimization | 5 | 2 | 3 | 2 | **3.05** |

In this example, **customer support triage** is the best candidate: high feasibility, manageable risk, good organizational fit. Fraud detection scores highest on business impact but is riskier and more complex.

## Decision Rules

1. **Never start with your hardest problem** — Pick a use case that's technically straightforward but delivers visible results
2. **Avoid "science projects"** — If you can't explain the expected ROI in one sentence, it's not ready
3. **Prefer processes with clear feedback loops** — You need to know if the AI is doing well or badly
4. **Start where data is cleanest** — Poor data quality is the #1 migration killer
