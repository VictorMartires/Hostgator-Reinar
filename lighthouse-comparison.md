# Lighthouse before/after comparison

- Before: `http://127.0.0.1:3001/portfolio.html`
- After: `http://127.0.0.1:3000/portfolio.html`
- Runs per state/device: `1`
- Category: `performance`

## Mobile

| Metric | Before median | After median | Delta |
|---|---:|---:|---:|
| performance | 84 | 84 | +0.000000 |
| cls | 0.068975 | 0.068975 | +0.000000 |
| lcp_ms | 4352 ms | 4352 ms | -0.160000 |
| fcp_ms | 1520 ms | 1519 ms | -0.524000 |
| tbt_ms | 0 ms | 0 ms | +0.000000 |
| transfer_bytes | 1285 KiB | 1285 KiB | -29 |

Median is preferred because Lighthouse lab runs can vary, especially when external resources are present.

## Desktop

| Metric | Before median | After median | Delta |
|---|---:|---:|---:|
| performance | 99 | 99 | +0.000000 |
| cls | 0.064891 | 0.064891 | +0.000000 |
| lcp_ms | 804 ms | 804 ms | -0.456000 |
| fcp_ms | 422 ms | 425 ms | +3 |
| tbt_ms | 0 ms | 0 ms | +0.000000 |
| transfer_bytes | 1297 KiB | 1298 KiB | +99 |

Median is preferred because Lighthouse lab runs can vary, especially when external resources are present.
