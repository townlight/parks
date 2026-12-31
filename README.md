# Townlight Parks 0.2.0

Townlight Parks, in the Townlight for Windows public beta, handles parks facilities, reservations, programs, enrollment and maintenance for town staff and residents. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

**Status:** Townlight Parks 0.2.0 ships in the signed [Townlight for Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) public beta. This describes the `townlight-parks` 0.2.0 source tree (`import townlight_parks`) against Townlight Core `1.3.0.dev6` on unreleased `main`; the signed Windows 1.13.0.3 MSI ships Townlight Parks 0.2.0 with Townlight Core `1.3.0.dev4`.

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

In the [Windows 1.10.0.1 acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.10.0.1/ACCEPTANCE-Windows-1.10.0.1.md): Hosted Windows checks covered resident Parks, reservations, enrollment, payments, refunds, maintenance, Records archiving and recovery. The staff workflow completed eight observed milestones across 311, Communications and Parks. The earlier Windows release `1.9.3.2` does **not** include Parks.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

## What Parks 0.2.0 implements

Parks adds a real parks and recreation workflow to the Townlight Suite source:

- Public facility and program catalogue, availability, booking and registration forms.
- Facility reservations with recurrence, setup/cleanup buffers, closures/blackouts, rescheduling and cancellation. Resource and session rows are locked in the same transaction as overlap checks and occupancy writes; recurrences are all-or-nothing and lock in stable order.
- Households, participants and minor/accessibility/contact data kept private. Public pages expose catalogue and availability only, never household, participant, minor, accommodation, contact or private tracking details.
- Programs and sessions with eligibility, capacity, enrollment, waitlists, promotion, private rosters and idempotent attendance check-in.
- Fees, deposits, refunds and reconciliation in integer cents with explicit currency. Offline payments and refunds are recorded in an append-only ledger with staff actor and reference.
- Optional hosted Stripe Checkout adapter for online payment. No Stripe account is configured by default, and **no live charge has been verified**. Card data does not enter Townlight. Provider return URLs are not payment proof; the host retrieves and verifies provider transaction, amount, currency and obligation identity before recording a ledger payment.
- Maintenance links create real 311 requests with durable idempotency, actual location/photo bytes and returned 311 request identity.
- Explicitly approved public closures and program descriptions can become Communications source snapshots.
- Records private ZIP archive/readback and approved aggregate Data export. Records archive access remains permission-controlled; Data exports exclude participant/contact/accommodation details.

## Suite context and roles

This is part of the Townlight Suite: TypeScript staff surfaces plus Python runtime, resident portal and encrypted command handling. Existing roles remain `local-admin`, `city-staff` and `clerk`; Records archive permission is separate. Parks reuses the shared command/session proof and allocation-receipt approach used by 311 and Communications.

A separate development-only demonstration entry point is retained as a foundation. It is **not** the full Suite authentication path, not a normal installer, and not the ordinary city-staff deployment route. Ordinary city staff should use the signed Townlight for Windows 1.13.0.3 installer.

## Source installation and migrations

- Target: Windows, Python `>=3.11`.
- Package: `townlight-parks==0.2.0`; import: `townlight_parks`; Core target on unreleased `main`: `townlight-core==1.3.0.dev6` (the signed Windows 1.13.0.3 MSI ships Townlight Parks 0.2.0 with Townlight Core `1.3.0.dev4`).
- For development on `main`, install Core from the `townlight/core` `v1.3.0.dev6` release tag: `python -m pip install "townlight-core @ git+https://github.com/townlight/core.git@v1.3.0.dev6"`. The `townlight-core==1.3.0.dev6` package requirement is not a promise of PyPI availability.
- Database schema: `townlight_parks`. Production bootstrap is `False`; tables are created only through explicit, programmatic migrations (through the package migrations module). Parks 0.2.0 does not add a migration CLI.
- Configure database credentials and hosted payment secrets outside source control. Do not place secrets or card details in configuration files, logs or the repository.

## Privacy, concurrency and recovery

Private tracking links, CSRF checks and session ownership protect resident commands. Durable command identities prevent replay duplication; queued work is not confirmed until the host applies it.

Back up the database, managed files, portal inbox, profile encryption keys and publisher queue together. Restart must reopen durable requests and resume known-safe jobs without duplicates. Payment intents and refund intents persist across restart; ambiguous provider outcomes are reconciled before retry.

## Agent-Ready Standard v1.0

Townlight Parks implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

### For Non-Technical Users

Townlight Parks publishes a small public discovery surface for automated assistants: `/robots.txt`, `/llms.txt`, and a read-only OpenAPI description at `/api/v1/public/openapi.json`. Public live-agent read access is on by default; AI training crawlers are off by default. This is on unreleased `main`. The Windows 1.13.0.3 MSI does not include it.

Staff can turn public-agent access on or off and set a per-minute rate limit through the authenticated Agent Access API (`/api/v1/agent/policy`). These Agent Access controls are API-only on unreleased `main` (a dedicated Agent Access UI panel or CLI is pending). Delegated agent access is off until a staff operator mints a scoped `tl_agent_...` Bearer token and enables it.

### For IT and Technical Staff

- Discovery endpoints: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes (policy and shared per-client rate limit): `GET /`, `GET /townlight_parks`, and `POST /api/v1/townlight_parks/policy-answer`, `POST /api/v1/townlight_parks/program-answer`.
- Persisted parks workpaper routes (agent tokens blocked; not public and not rate-limited): `POST /api/v1/townlight_parks/registration-assistance`, `GET /api/v1/townlight_parks/registration-assistance/{assistance_id}`, `POST /api/v1/townlight_parks/maintenance-triage`, `GET /api/v1/townlight_parks/maintenance-triage/{triage_id}`. All four routes require the `X-Townlight-Parks-Staff-Key` staff key matching `TOWNLIGHT_PARKS_STAFF_API_KEY` with `X-Townlight-Parks-Role: staff` (503 when the key is not configured, 403 when missing or wrong); the POST routes persist records when `TOWNLIGHT_PARKS_WORKPAPER_DB_URL` is configured (stateless otherwise) and the GET routes return `503` without persistence.
- Operator controls (human staff-key session: `X-Townlight-Parks-Staff-Key` matching `TOWNLIGHT_PARKS_STAFF_API_KEY` with `X-Townlight-Parks-Role: staff`; unconfigured 503, wrong role or missing/invalid key 403): `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`.
- API docs and docs assets (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`): agent tokens blocked.
- Delegated MCP endpoint: `POST /api/v1/agent/mcp` (JSON-RPC 2.0; default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `parks_health`).
- Environment defaults: `TOWNLIGHT_PARKS_PUBLIC_AGENTS_ENABLED` (default true), `TOWNLIGHT_PARKS_AI_TRAINING_ALLOWED` (default false), `TOWNLIGHT_PARKS_DELEGATED_AGENTS_ENABLED` (default false), and the rate-limit environment variable documented in `docs/AGENT-API.md` (default 60 per minute).
- Behind a reverse proxy, start the app with `uvicorn --proxy-headers --forwarded-allow-ips=<gateway IP>` (never `*`) so per-client rate limits see the real client address.
- See `docs/AGENT-API.md` for the full route and policy reference, and `install-manifest.json` for the Windows 1.13.0.3 Level 1 manifest.

### Agent-Ready architecture

```mermaid
flowchart LR
  Agent["Public agent or delegated MCP agent"] --> Disc["Discovery: /robots.txt, /llms.txt, /api/v1/public/openapi.json"]
  Disc --> Public["Public routes: /, /health, /townlight_parks, public helper POST routes"]
  Agent --> MCP["POST /api/v1/agent/mcp (scoped Bearer token, default off)"]
  Operator["Human operator (staff key)"] --> Controls["Agent Access API (policy, tokens, audit)"]
  Controls --> Sidecar["Agent Access sidecar (policy, tokens, audit log)"]
  Sidecar --> Gate["Public-agent OFF switch and shared rate limit"]
  Gate --> Public
  Sidecar --> MCP
  Public --> Core["Townlight Core 1.3.0.dev6"]
  MCP --> Core
  Controls --> Core
```

## Documentation and licensing

- [User manual](USER-MANUAL.md)
- [Architecture notes](docs/architecture.md)
- [Agent API guide](docs/AGENT-API.md)
- [Agent discovery overview](docs/llms.txt)
- [Install manifest](install-manifest.json)
- [Landing page](docs/index.html)

Licensing: code under Apache-2.0; documentation under CC BY 4.0. See `LICENSE-CODE` and `LICENSE-DOCS`.
