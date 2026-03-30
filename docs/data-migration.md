# Data Migration Guide

Data preparation is typically 60-70% of the total effort in an AI migration. This guide covers the key strategies and common pitfalls.

## The Data Migration Pipeline

```
Source Systems → Extract → Profile → Clean → Transform → Validate → Load → Monitor
```

### Step 1: Data Profiling

Before migrating anything, understand what you have:

```python
"""
Simple data profiling script.
Run this against your source data to understand its shape.
"""
import pandas as pd
from pathlib import Path


def profile_dataset(filepath: str) -> dict:
    """Generate a data quality profile for a CSV dataset."""
    df = pd.read_csv(filepath)
    
    profile = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "memory_mb": df.memory_usage(deep=True).sum() / 1024 / 1024,
        "columns": {}
    }
    
    for col in df.columns:
        col_profile = {
            "dtype": str(df[col].dtype),
            "null_count": int(df[col].isnull().sum()),
            "null_pct": round(df[col].isnull().mean() * 100, 2),
            "unique_count": int(df[col].nunique()),
            "sample_values": df[col].dropna().head(3).tolist()
        }
        
        if df[col].dtype in ["int64", "float64"]:
            col_profile["min"] = float(df[col].min())
            col_profile["max"] = float(df[col].max())
            col_profile["mean"] = round(float(df[col].mean()), 4)
            col_profile["std"] = round(float(df[col].std()), 4)
        
        profile["columns"][col] = col_profile
    
    return profile


if __name__ == "__main__":
    import json
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python profile_data.py <path_to_csv>")
        sys.exit(1)
    
    result = profile_dataset(sys.argv[1])
    print(json.dumps(result, indent=2))
```

### Step 2: Data Cleaning Strategies

| Issue | Strategy | Tool |
|-------|----------|------|
| Missing values | Impute or drop based on % missing and column importance | pandas, sklearn |
| Duplicates | Deduplicate using business key, keep most recent | pandas |
| Inconsistent formats | Standardize (dates, phones, addresses) before migration | regex, dateutil |
| Outliers | Flag and review — don't auto-remove without domain input | scipy, IQR method |
| Encoding issues | Convert to UTF-8, handle special characters | chardet |

### Step 3: Validation

Every data migration needs a validation step. Compare source and destination:

- **Row counts match** (or differences are explained)
- **Checksums match** for critical columns
- **Business rules still hold** (e.g., every order has a customer)
- **AI model performance** on migrated data matches performance on original data

## Common Pitfalls

1. **Migrating bad data faster** — AI amplifies data quality issues. Clean first.
2. **Losing data lineage** — Document every transformation so you can trace predictions back to source data.
3. **Ignoring temporal aspects** — AI models trained on historical data may not account for trends and shifts.
4. **Over-engineering the pipeline** — Start simple. A cron job and pandas beats Spark for most mid-size datasets.
