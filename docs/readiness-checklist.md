# Migration Readiness Checklist

Score each item 0-3 (0 = not started, 1 = early stage, 2 = mostly ready, 3 = fully ready). A total score below 60% suggests you need more preparation before starting migration.

## Data Readiness (30% weight)

| # | Item | Score |
|---|------|-------|
| 1 | Historical data is available in a queryable format | |
| 2 | Data quality has been assessed (completeness, accuracy, consistency) | |
| 3 | Data lineage is documented — you know where each field comes from | |
| 4 | PII/sensitive data is identified and governance rules are defined | |
| 5 | Data volume is sufficient for the AI approach you're considering | |
| 6 | A data pipeline exists or can be built to feed the AI system | |
| 7 | Ground truth labels exist (for supervised learning use cases) | |
| 8 | Data refresh frequency is defined (batch vs. real-time) | |
| 9 | Data access permissions are in place for the AI team | |
| 10 | Edge cases and outliers in the data have been cataloged | |

## Infrastructure Readiness (20% weight)

| # | Item | Score |
|---|------|-------|
| 11 | Compute resources are provisioned (GPU/CPU for training and inference) | |
| 12 | Model serving infrastructure is planned (API gateway, load balancer) | |
| 13 | CI/CD pipeline supports model deployment (not just code) | |
| 14 | Monitoring and alerting covers model performance, not just uptime | |
| 15 | Rollback mechanism exists for reverting to the legacy system | |
| 16 | Latency requirements are defined and achievable | |
| 17 | Cost model for inference is understood (tokens, GPU hours, API calls) | |
| 18 | Security review for AI-specific risks is planned | |

## Team Readiness (25% weight)

| # | Item | Score |
|---|------|-------|
| 19 | At least one team member has production ML/AI experience | |
| 20 | Domain experts are available to validate AI outputs | |
| 21 | Team understands the difference between ML experimentation and production | |
| 22 | On-call rotation includes someone who can debug model issues | |
| 23 | QA team knows how to test probabilistic systems | |
| 24 | Training plan exists for end users of the new AI system | |
| 25 | Executive sponsor is identified and engaged | |

## Organizational Readiness (25% weight)

| # | Item | Score |
|---|------|-------|
| 26 | Success metrics are defined and agreed upon by stakeholders | |
| 27 | Budget covers the full migration (not just the proof of concept) | |
| 28 | Timeline expectations are realistic (6-12 months for enterprise) | |
| 29 | Legal/compliance has reviewed AI usage for this use case | |
| 30 | Change management plan exists for affected teams | |
| 31 | Fallback plan is documented if AI system doesn't meet targets | |
| 32 | Communication plan keeps stakeholders informed of progress | |
| 33 | Vendor/partner evaluation is complete (if using external AI services) | |

## Scoring

- **80-100%**: Ready to begin migration
- **60-79%**: Address gaps in lowest-scoring categories first
- **40-59%**: Significant preparation needed — consider a smaller pilot first
- **Below 40%**: Focus on foundational readiness before planning migration
