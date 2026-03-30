# Parallel Run Strategy

Running the legacy system alongside the new AI system is the safest migration approach. This document explains how to structure a parallel run.

## Why Parallel Runs Matter

A parallel run lets you:
- Compare AI output against the known-good legacy system
- Build confidence with stakeholders before cutover
- Catch edge cases the AI handles differently
- Measure actual (not projected) performance improvement

## Architecture Pattern

```
                    ┌──────────────┐
                    │   Request    │
                    │   Router     │
                    └──────┬───────┘
                           │
                    ┌──────┴───────┐
                    │              │
              ┌─────▼─────┐ ┌─────▼─────┐
              │  Legacy    │ │  AI       │
              │  System    │ │  System   │
              └─────┬─────┘ └─────┬─────┘
                    │              │
              ┌─────▼─────┐ ┌─────▼─────┐
              │  Legacy    │ │  AI       │
              │  Result    │ │  Result   │
              └─────┬─────┘ └─────┬─────┘
                    │              │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │  Comparator  │
                    │  (logs diff) │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │  Decision:   │
                    │  Use Legacy  │
                    │  (for now)   │
                    └──────────────┘
```

## Phases

### Phase 1: Shadow Mode (2-4 weeks)
- Both systems process every request
- **Legacy result is always returned** to the user
- AI result is logged for comparison
- Goal: Measure accuracy delta

### Phase 2: Canary Mode (2-4 weeks)
- Route 5-10% of traffic to the AI system
- Monitor error rates, latency, and user feedback
- Automatic rollback if error rate exceeds threshold
- Goal: Validate real-world performance

### Phase 3: Gradual Rollout (4-8 weeks)
- Increase AI traffic: 10% → 25% → 50% → 75% → 100%
- Keep legacy system running but idle
- Goal: Full migration with safety net

### Phase 4: Legacy Decommission
- AI handles 100% of traffic for 2+ weeks with no issues
- Legacy system is archived (not deleted — you may need it for audits)
- Monitoring continues at elevated sensitivity for 30 days

## Comparison Metrics

Track these during parallel run:

| Metric | How to Measure | Acceptable Delta |
|--------|---------------|-----------------|
| Accuracy | % of matching outputs | >95% agreement |
| Latency | P50, P95, P99 response time | AI within 2x of legacy |
| Cost | $ per 1000 requests | AI within budget target |
| Edge cases | Manual review of disagreements | All explainable |
| User satisfaction | Survey or NPS | No decrease |
