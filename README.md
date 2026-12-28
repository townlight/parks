# Townlight Parks 0.2.0

Townlight Parks, in the Townlight for Windows public beta, handles parks facilities, reservations, programs, enrollment and maintenance for town staff and residents. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

**Status:** Townlight Parks 0.2.0 ships in the signed [Townlight for Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) public beta. This describes the `townlight-parks` 0.2.0 source tree (`import townlight_parks`) against Townlight Core `1.3.0.dev4`.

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
- Package: `townlight-parks==0.2.0`; import: `townlight_parks`; Core target: `townlight-core==1.3.0.dev4`.
- For development, install Core from the `townlight/core` `v1.3.0.dev4` release tag: `python -m pip install "townlight-core @ git+https://github.com/townlight/core.git@v1.3.0.dev4"`. The `townlight-core==1.3.0.dev4` package requirement is not a promise of PyPI availability.
- Database schema: `townlight_parks`. Production bootstrap is `False`; tables are created only through explicit, programmatic migrations (through the package migrations module). Parks 0.2.0 does not add a migration CLI.
- Configure database credentials and hosted payment secrets outside source control. Do not place secrets or card details in configuration files, logs or the repository.

## Privacy, concurrency and recovery

Private tracking links, CSRF checks and session ownership protect resident commands. Durable command identities prevent replay duplication; queued work is not confirmed until the host applies it.

Back up the database, managed files, portal inbox, profile encryption keys and publisher queue together. Restart must reopen durable requests and resume known-safe jobs without duplicates. Payment intents and refund intents persist across restart; ambiguous provider outcomes are reconciled before retry.

## Documentation and licensing

- [User manual](USER-MANUAL.md)
- [Architecture notes](docs/architecture.md)
- [Landing page](docs/index.html)

Licensing: code under Apache-2.0; documentation under CC BY 4.0. See `LICENSE-CODE` and `LICENSE-DOCS`.
