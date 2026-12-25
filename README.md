# SLO burn-rate monitoring

Evaluate a 99.9% availability goal over aligned five-minute and one-hour windows.

## Run locally

Use Python 3.11 or newer with the standard library. The sample uses synthetic data.

    python burn.py
    python -m unittest -v

## Sample output

```text
{
  "state": "page",
  "burn": {
    "5": 19.999999999999982,
    "60": 16.66666666666665
  }
}
```

## Exercise

The fixture produces a page candidate. Set the final five error counts to zero to see the short window recover. An empty traffic window reports no data.

## Operational notes

Inspect alerts.yml with `promtool check rules alerts.yml`. The sample Prometheus rule assumes an API request counter with a code label and requires two minutes of sustained breach. The Python replay evaluates one instant using bucket totals. Prometheus uses extrapolated rates. Add a separate missing-telemetry alert in a real service.
