# Project Context

**Project**: NearMint
**Last Updated**: 2026-06-01
**Team**: Solo Developer

---

## Document As You Go

**Status**: ✅ ACTIVE

When active, classify every request before acting:
- **Story** (S-###) — create, add, build, implement
- **Issue** (I-###) — fix, broken, bug, wrong
- **Spike** (SP-###) — research, explore, investigate

Log one-liner to `.ai/log/current.md` before starting. Write to knowledge base only if worth remembering.

To deactivate: say "turn off document as you go"

---

## Overview

NearMint is a robust digital portfolio tracker and future peer-to-peer trading ecosystem engineered to bring high-speed digitization, accurate condition-based pricing, and trustless physical escrow logistics to the alternative asset market.

**Primary Goal**: To eliminate the extreme friction and user fatigue associated with manually digitizing and valuing portfolios of 1,000+ disparate assets. It systematically removes the bottleneck of manual text entry and solves the pervasive trust deficit in peer-to-peer trading by integrating programmable escrow.
**Target Users**: High-volume collectors, investors, and active players of Trading Card Games (TCGs) and sports cards who demand efficient creative workflows and require an operational toolset to quickly ingest, price, and display large physical portfolios without manual intervention.

---

## Tech Stack

- **Language**: TypeScript
- **Frontend Framework**: React
- **Backend Framework**: FastAPI
- **Architecture**: Modular Monolith
- **Database**: PostgreSQL
- **Styling**: Tailwind CSS
- **State Management**: TanStack Query
- **Build Tool**: Vite
- **Testing**: Vitest
- **Deployment**: Vercel

---

## Team & Ownership

| Role | Name/Team | Owns |
|------|-----------|------|
| Solo Developer | cbroo | Core Application & Architecture |

---

## Project Status

**Phase**: Development (Alpha Initialization / Day Zero)

### Current Focus

Building an ironclad data foundation and a multi-modal Alpha ingestion pipeline to process a 1,000+ card portfolio efficiently with minimal cloud compute overhead.

#### Priorities
- Initialize the Supabase PostgreSQL database and structural relational schemas.
- Configure native Postgres Full-Text Search to enable rapid, local fuzzy matching of card variants.
- Build the Python data seeding script to cache local TCG catalogs and prevent unnecessary API calls.
- Develop the local Python worker for multi-modal computer vision ingestion (video batch processing, live webcam, and foot-pedal integration).
- Integrate real-time pricing APIs (JustTCG, eBay) to dynamically append market values during the ingestion pipeline.

---

## Key Links

| Resource | URL |
|----------|-----|
| Repository | https://github.com/ForaeFactory/nearmint.git |
| Staging | TBD (No Web UI yet) |
| Production | TBD (No Web UI yet) |

---

## For AI Agents

1. Read `.ai/knowledge/context.md` before any significant work
2. Write decisions to `.ai/knowledge/decisions/` when you make architectural choices
3. Write issues to `.ai/knowledge/issues/` when you find problems
4. Keep one-liners short in `.ai/log/current.md`
5. Never delete knowledge files — update them

**Maintained By**: Solo Developer
**Last Review**: 2026-06-01
