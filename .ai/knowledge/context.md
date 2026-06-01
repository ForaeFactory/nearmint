# Project Knowledge — NearMint

**Last Updated**: 2026-06-01
**Status**: Living document — update this as the project evolves

---

## What This Project Does

NearMint is a comprehensive trading card and collectibles platform that combines high-throughput computer vision ingestion with real-time, multi-source valuation. It allows users to rapidly digitize massive physical collections using multi-modal inputs—such as live camera feeds, video batching, and foot-pedal rigs—and will ultimately scale into a secure, escrow-backed peer-to-peer marketplace.

---

## Key Architectural Decisions

_Decisions are recorded in `.ai/knowledge/decisions/`_
_This section links to the most important ones:_

| Decision | Record | Date |
|----------|--------|------|
| _(replace with first decision title)_ | _(create file at `decisions/NNN-slug.md`)_ | _(YYYY-MM-DD)_ |

---

## Known Patterns

_Patterns that have emerged and should be followed:_

- **Edge Isolation & Local Inference**: Processing heavy computer vision/YOLO tasks on a local worker to eliminate early cloud compute bills.
- **Direct Database Access**: Next.js frontend connects directly to Supabase client libraries for real-time state sync.

---

## Known Issues

_Open issues are tracked in `.ai/knowledge/issues/`_

| Issue | Record | Status |
|-------|--------|--------|
| _(replace with first issue title)_ | _(create file at `issues/NNN-slug.md`)_ | _(Open / Closed)_ |

---

## What To Avoid

_Anti-patterns that have burned us:_

- **Cloud-Based CV for Ingestion**: Avoid running OCR/YOLO models in cloud functions/workers to prevent high API and compute bills during initial load phases.

---

## System Architecture & Integration

Based on the [North Star Document](file:///c:/Users/cbroo/Desktop/NearMint/docs/north-star.md):
- **Database (SSoT)**: Supabase PostgreSQL.
- **Search Engine**: Native Postgres Full-Text Search utilizing generated `tsvector` columns and GIN indexing for fast fuzzy variant matches.
- **Frontend**: Next.js / React (connecting directly to Supabase client libraries).
- **Local Compute Worker**: Python 3.x script for OpenCV camera feeds, foot-pedal listeners, and `ultralytics` YOLO11 inference.
- **Ingestion Pipeline**: Local YOLO OBB crop/deskew -> CardSight AI / Ximilar magic_ai for identification -> JustTCG (TCG values) / eBay Sold History (sports cards pricing).
- **Financial Flow**: Stripe Connect Express with manual payout schedules, triggered via middleman-verified delivery webhooks.

---

## Current State Summary

_Updated after each major sprint or milestone:_

The project is at day zero (Alpha initialization phase). The immediate operational backbone is being constructed. Current pending tasks include establishing the local Python environment, spinning up the Supabase PostgreSQL database, configuring native full-text search for catalog indexing, and writing the initial ingestion worker to parse and seed local catalog data.
