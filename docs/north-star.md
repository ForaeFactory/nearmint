# 1. North Star Document: The NearMint Vision

**Executive Summary**
The trading card and collectibles market is choked by extreme friction in digitization, fragmented pricing, and pervasive counterparty risk. NearMint eliminates these bottlenecks by merging high-throughput, multi-modal computer vision with multi-source pricing federation, culminating in a trustless, escrow-backed peer-to-peer (P2P) network. 

**Core Value Proposition**
To provide high-volume collectors with an unassailable operational backbone that rapidly transforms analog portfolios into highly liquid, accurately valued digital assets. 

**Strategic Pillars**
* **Frictionless Ingestion:** Zero manual text entry. Utilizing local edge-compute to process multi-modal inputs (live stream, batch video, hardware pedals) for maximum physical velocity.
* **Valuation Integrity:** Dynamic, multi-market data federation that adjusts instantly for an asset’s physical condition and real-time market clearing prices.
* **Trustless Exchange:** Eliminating counterparty risk via programmatic escrow and AI-assisted middleman authentication hubs.
* **Psychological Satisfaction:** Curating an immersive, tactile visual experience that mirrors the aesthetic pride of a physical binder.

**North Star Metric**
* **Total Volumetric Velocity (TVV):** The aggregate volume of physical cards successfully ingested, multiplied by the Gross Transaction Volume (GTV) executed directly from digital binders.

---

# 2. Business Requirements Document (BRD)

**Problem Statement**
Collectors managing 1,000+ assets suffer from intense onboarding fatigue due to manual data entry. Once digitized, static pricing tools fail to capture condition-based market realities. When attempting to liquidate or trade these assets, P2P networks expose users to rampant fraud and chargebacks.

**Business Objectives**
1.  Establish an efficient creative workflow for rapid inventory digitization that outperforms legacy incumbents.
2.  Capture high-value collector portfolios by providing accurate, aggregated net-worth analytics.
3.  Transition users from a freemium SaaS tracking model into a revenue-generating marketplace.

**Target Audience**
High-volume strategic card players, alternative asset investors, and sports memorabilia collectors who demand enterprise-grade portfolio management without bloated, exclusionary interfaces.

**Revenue Strategy (Phase 3)**
* **Marketplace Take Rate:** A percentage fee extracted via Stripe Connect on all cleared P2P cash bridges.
* **Authentication Fees:** Flat logistical fees for high-value assets routed through the platform's middleman hub.

---

# 3. Product Requirements Document (PRD)

**Phase 1: Alpha (The Ingestion Engine)**
*Focus: Personal pipeline validation and database seeding.*
* **Multi-Modal Capture UI:** A local dashboard integrating three capture workflows:
    * *Hold & Pause:* Live webcam structural similarity index (SSIM) auto-capture.
    * *Hardware Rig:* USB foot-pedal/keystroke event listener for high-speed, two-handed physical processing.
    * *Video Batching:* Background processing of `.mp4` files, extracting 1-2 FPS, deduplicating via visual hashing (`pHash`), and batching.
* **Automated Valuation:** Real-time data mapping appending JustTCG and eBay Sold History values to the exact card variant detected.

**Phase 2: Beta (The Digital Binder UI)**
*Focus: Portfolio visualization and user scale.*
* **Glassmorphic Grid System:** A responsive, virtualized layout simulating clear binder pages. 
* **Spatial Organization:** Drag-and-drop mechanics to manually curate pages without modal menus or drop-downs.
* **Social Showcasing:** Public read-only URLs for collectors to display their curated binders and aggregate ROI metrics.

**Phase 3: Production (The Escrow Marketplace)**
*Focus: Liquidity and secure exchange.*
* **Asymmetric Trade Engine:** UI supporting multi-card swaps combined with fiat cash bridges.
* **Programmatic Escrow:** Embedded financial flows that capture and hold funds securely during physical transit.
* **Middleman Hub Routing:** Automated generation of dual shipping labels, routing high-value trades to a central facility for 4-axis AI condition verification before final dispatch.

---

# 4. Technical Requirements Document (TRD)

**Infrastructure Philosophy**
A decoupled architecture favoring cost-efficiency and agility. Utilizing a fully-managed cloud database for state management and search, paired with localized edge-computing for heavy AI/vision tasks to completely bypass early-stage cloud compute bills.

**System Architecture**
* **Database (SSoT):** Supabase (PostgreSQL).
* **Search Engine:** Native Postgres Full-Text Search utilizing generated `tsvector` columns and GIN indexing for sub-50ms fuzzy matching.
* **Frontend:** Next.js / React (connecting directly to Supabase via client libraries for real-time portfolio syncing).
* **Local Compute Worker:** Python 3.x script running locally to handle OpenCV feed reading and `ultralytics` YOLO inference.

**Core Data Schema**
* `users`: Authentication, Stripe Connect IDs, reputation scores.
* `master_cards`: The global reference index, seeded via TCGCSV chunking. 
* `user_cards`: Specific physical instances owned, containing AI-graded condition and purchase price.
* `binder_layouts`: Spatial tracking (`page_number`, `vertical_position`, `horizontal_position`) for the frontend drag-and-drop UI.

**API Federation & Routing**
* **Edge Isolation:** Local YOLO11 Nano OBB crops and deskews the asset.
* **Identity Resolution:** Payload routed to CardSight AI (>95% confidence required). 
    * *Fallback:* Ximilar `magic_ai` endpoint utilized for failed primary hashes.
* **Pricing Federation:** * JustTCG API for condition-mapped TCG spreads.
    * eBay Sold History API + Regex filtering (to scrub "Best Offer" and "Reprint" noise) for sports variants.
* **Financial Escrow:** Stripe Connect Express utilizing delayed payouts (`transfer_schedule[interval] = manual`), triggered via webhook upon successful physical asset verification.