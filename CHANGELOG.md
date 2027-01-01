# Changelog

Releases already published keep the license they shipped with (AGPL-3.0-only). New versions are Apache-2.0 for code and CC BY 4.0 for documents.

## [Unreleased]

### Added

- Implemented the ForkCommons Agent-Ready Standard v1.0 on unreleased `main` (Level 3): runtime discovery (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and shared per-client public rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `parks_health`), and a bounded persisted audit log.
- Added `install-manifest.json` (Level 1 for the signed Windows 1.13.0.3 MSI; unreleased `main` Level 3), `docs/AGENT-API.md`, and `docs/llms.txt`.
- Added `fastapi>=0.135.0,<1.0.0` and moved the `main` dependency pin to `townlight-core==1.3.0.dev6` (the Windows 1.13.0.3 MSI ships Townlight Parks 0.2.0 with Townlight Core 1.3.0.dev4).
- Added regression tests in `tests/test_agent_ready.py` and an `agent-manifest` CI job.

### Changed

- Closes pre-existing repository debt: requires the configured staff key (`X-Townlight-Parks-Staff-Key` matching `TOWNLIGHT_PARKS_STAFF_API_KEY` with `X-Townlight-Parks-Role: staff`) on all four persisted parks workpaper routes (`POST`/`GET` registration-assistance and maintenance-triage; 503 when the key is not configured, 403 when missing or wrong), replaces the old `CivicSuite/townlight_parks` link label on the public page with `townlight/parks`, includes the Agent-Ready manifest and docs in the source distribution, refreshes pinned GitHub Actions commit SHAs, and adds trailing-newline and `root_path` regression coverage.

## [0.2.0] - Unreleased

### Added

- Source integration candidate for `townlight-parks` 0.2.0 (`import townlight_parks`) against Townlight Core `1.3.0.dev2`.
- Completed source capabilities: public catalogue and availability, booking and registration, recurring reservations with buffers and closures, private households and participants, sessions with eligibility/capacity/waitlists/attendance, integer-cent ledger and refunds, real 311 maintenance links, approved Communications snapshots, Records private archive, approved aggregate Data export, and notifications outbox.
- Optional hosted Stripe Checkout adapter; no Stripe account is configured and no live charge has been verified.

### Changed

- New source package name `townlight-parks`; target Core `townlight-core==1.3.0.dev2`.
- Documentation links and architecture notes updated for the 0.2.0 source candidate.

No installed build, signed installer, download, or production acceptance is claimed.

## [0.1.1] - 2026-04-28

### Added

- Optional SQLAlchemy-backed registration assistance and maintenance triage workpaper records via `CIVICPARKS_WORKPAPER_DB_URL`.
- Registration assistance and maintenance triage retrieval endpoints for persisted records.

### Changed

- Dependency-alignment release: moved CivicParks to `civiccore==0.3.0` while preserving the existing v0.1.0 runtime foundation behavior.
- Updated CI, verification gates, package metadata, docs, runtime tests, landing page, and public UI labels for the v0.1.1 release.

## [0.1.0] - 2026-04-27

### Added

- CivicParks runtime foundation with FastAPI health, root, public UI, and deterministic API endpoints.
- Parks policy Q&A, program/facility Q&A, registration-link assistance, and maintenance request triage helpers.
- Professional docs, browser QA artifacts, GitHub community templates, placeholder-import gate, release gate, and package build.
