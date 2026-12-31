#!/usr/bin/env bash
set -euo pipefail

for file in README.md README.txt USER-MANUAL.md USER-MANUAL.txt CHANGELOG.md CONTRIBUTING.md LICENSE LICENSE-CODE LICENSE-DOCS SECURITY.md SUPPORT.md CODE_OF_CONDUCT.md docs/index.html install-manifest.json docs/AGENT-API.md docs/llms.txt townlight_parks/agent_ready.py tests/test_agent_ready.py; do
  test -f "$file" || { echo "VERIFY-DOCS: missing $file"; exit 1; }
done

for pattern in CivicUtility civicutility CivicElections civicelections CivicCourt civiccourt CivicSafety civicsafety CivicLibrary civiclibrary "0.1.1.dev0" "~=0.2" MIT; do
  if grep -Fq "$pattern" README.md README.txt USER-MANUAL.md USER-MANUAL.txt docs/index.html CHANGELOG.md; then
    echo "VERIFY-DOCS: stale marker found: $pattern"
    exit 1
  fi
done

for file in CONTRIBUTING.md LICENSE LICENSE-CODE LICENSE-DOCS SECURITY.md SUPPORT.md CODE_OF_CONDUCT.md docs/architecture.md docs/architecture-townlight-parks.svg docs/github-discussions-seed.md; do
  test -f "$file" || { echo "VERIFY-DOCS: missing professional artifact $file"; exit 1; }
done

echo "==> Manual structure check"
for file in README.md README.txt USER-MANUAL.md USER-MANUAL.txt; do
  if ! grep -Fq "Windows 1.13.0.3 current release" "$file"; then
    echo "VERIFY-DOCS: missing current release header in $file"
    exit 1
  fi
  if ! grep -Fq "Agent-Ready Standard v1.0" "$file"; then
    echo "VERIFY-DOCS: missing Agent-Ready Standard v1.0 section in $file"
    exit 1
  fi
done

echo "VERIFY-DOCS: PASSED"
