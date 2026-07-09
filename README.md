# SeanPropApp Benchmarks

Open, versioned benchmark data for [SeanPropApp](https://seanpropapp.com), a bring-your-own-key web app that runs a rigorous, repeatable business-proposition analysis on any company or product idea (18 chained modules: market sizing, ICP, competition, positioning, GTM, unit economics, moat, and more).

This repo is the **data layer** for the benchmark studies. The narrative, charts, and citable findings live on the app's benchmark pages (`https://seanpropapp.com/benchmark`); the raw results, manifests, and aggregators live here so anyone (people or LLMs) can inspect, reproduce, and cite the exact numbers.

## Why a public repo

- **Transparent and reproducible.** Every published figure traces to a raw file here.
- **Crawlable.** Plain Markdown and JSON, no login, no zip prompts. Easy for search engines and LLMs to ingest.
- **Versioned over time.** Each study refresh is a new dated, model-stamped slice. Old slices are never overwritten, so the corpus becomes a time series of model performance on the same fixed inputs.

## Structure

```
INDEX.json                         Catalog of studies + slices (start here; machine-readable)
methodology/                       How studies are run + the integrity rules
studies/
  token-efficiency/                Study: how much context can you compress before quality breaks?
    README.md                      Study overview + headline
    v1.0_2026-07-02/               A dated slice (a point-in-time run)
      manifest.json                What was run: versions, models, companies, arms, n, judges
      results/                     Aggregated numbers (added as data is published)
```

Future slices append as siblings (e.g. `v1.1_<date>_sonnet-5/`); the Sonnet 4.6 slice stays as historical record.

## Integrity rules (short version)

- Results are **point-in-time snapshots** carrying their model versions and dates.
- Cost basis is the app's assembled API prompt at list price, **no caching** (what a BYOK user actually pays). CLI-harness token/cost fields are never quoted.
- Scope is stated explicitly and never over-generalised.

Full rules: [`methodology/STANDARDS.md`](methodology/STANDARDS.md).

## License

Data is published for transparency and citation. See the app's [methodology](https://seanpropapp.com/methodology) for how the analyses are produced.
