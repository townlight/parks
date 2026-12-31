<a id="civicparks-agent-notes"></a>

# Townlight Parks Agent Notes

- Scope and existing roles are defined by the owner-approved `PARKS-DESIGN.md` complete bounded candidate; v0.2.0 is a real Windows parks candidate, not released.
- Preserve the Townlight Core dependency direction and required CI; do not add extra gates or readiness claims.
- Keep staff data inside its private boundary; do not add AI or legal claims.
- Use actual transaction and payment-provider verification only; no registration-link or payment-mandate runtime is claimed.
- This project sets no fixed model for any job. The lead session decides how to do the work. If Scott names a model, use that model.
- Windows only. Hold software tag and publish.
- Agent-Ready Standard v1.0 is wired on unreleased `main` (Level 3): `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`, `/api/v1/agent/*`, `install-manifest.json`, `docs/AGENT-API.md`, and `docs/llms.txt`. `townlight-core==1.3.0.dev6` is the `main` dependency pin; the signed Windows 1.13.0.3 MSI ships Townlight Parks 0.2.0 with Townlight Core `1.3.0.dev4`.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
