# Nostr Public Zaps & Decentralized Tipping Social Graph Dataset (1.3M+ Receipts)

> Real-money Lightning zap receipts, sender/recipient pubkeys, amounts, and tipped notes on Nostr — converted from 755 MB SQLite into columnar ZSTD Parquet for crypto/social-graph analytics.

[![Rows](https://img.shields.io/badge/rows-1,950,750-blue)](#dataset-files)
[![Format](https://img.shields.io/badge/format-Parquet%20%2B%20CSV-brightgreen)](#quick-start)
[![Updated](https://img.shields.io/badge/updated-2026-12-16-orange)](#dataset-files)

## Highlights

- **Ready-to-use ZSTD Parquet** (`1,950,750` total rows, `105.8 MB` compressed) — compact, columnar, instant analytics.
- **Instant GitHub preview**: inspect the first 1,000 rows directly in your browser at [`data/sample_1k.csv`](data/sample_1k.csv).
- **Schema & metadata**: full column definitions and row stats in [`data/schema.json`](data/schema.json).

## Dataset Files

Full Parquet files are attached to GitHub Release [`v2026.12`](https://github.com/open-data-benchmarks/nostr-zaps-social-graph/releases/tag/v2026.12):

| Dataset File (ZSTD Parquet) | Rows | Size | Direct Download |
| --- | --- | --- | --- |
| `nostr_zaps.parquet` | 1,305,759 | 83.58 MB | [Download Parquet](https://github.com/open-data-benchmarks/nostr-zaps-social-graph/re |
| `nostr_notes.parquet` | 644,982 | 22.27 MB | [Download Parquet](https://github.com/open-data-benchmarks/nostr-zaps-social-graph/re |
| `nostr_cursors.parquet` | 9 | 0.00 MB | [Download Parquet](https://github.com/open-data-benchmarks/nostr-zaps-social-graph/re |

## Dataset Tables Overview

| Parquet Table | Rows | Compressed Size | Key Columns |
| --- | --- | --- | --- |
| `nostr_zaps.parquet` | 1,305,759 | 83.58 MB | id, created_at, sender, recipient, target_event, target_addr |
| `nostr_notes.parquet` | 644,982 | 22.27 MB | id, created_at, pubkey, kind, content, root_id |
| `nostr_cursors.parquet` | 9 | 0.00 MB | relay, until_ts, done, pages, error |

## Quick Start

### DuckDB (query remote Parquet directly, zero manual download)

```python
import duckdb

url = "https://github.com/open-data-benchmarks/nostr-zaps-social-graph/releases/download/v2026.12/nostr_zaps.parquet"
df = duckdb.sql(f"SELECT * FROM read_parquet('{url}') LIMIT 20").df()
print(df.head())
```

### Pandas / Polars (local sample or downloaded Parquet)

```python
import pandas as pd

# Preview sample included directly in this repo
sample = pd.read_csv("data/sample_1k.csv")

# Or load the full Parquet release file
# full = pd.read_parquet("nostr_zaps.parquet")
```

## Schema Preview (`nostr_zaps.parquet`)

| Column | Parquet Type |
| --- | --- |
| `id` | `VARCHAR` |
| `created_at` | `BIGINT` |
| `sender` | `VARCHAR` |
| `recipient` | `VARCHAR` |
| `target_event` | `VARCHAR` |
| `target_addr` | `VARCHAR` |
| `amount_msat` | `BIGINT` |
| `comment` | `VARCHAR` |
| `relay` | `VARCHAR` |

## Reproducible Collection & Live Refresh

Historical files are provided as static ZSTD Parquet releases. For teams extending this schema with ongoing live collection, see `scripts/fetch_latest.py` (uses [EveryInfra](https://everyinfra.com/?ref=g3-gh-nostr-d&utm_source=github&utm_medium=dataset&utm_campaign=nostr-zaps-social-graph) for structured `crypto-social` endpoints; independent benchmarks at [BestDataAPI](https://bestdataapi.com/)).


---

_Data provenance: cleaned, standardized to Parquet, sliced, and derived from public open datasets (including xiaoyangyyy/nostr-zaps and public Nostr relay zap receipt events (NIP-57)) and enriched with reproducible refresh tooling._
