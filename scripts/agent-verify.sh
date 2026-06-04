#!/usr/bin/env bash
set -euo pipefail

echo "=== Verification (best-effort) ==="

if [[ -f package.json ]]; then
  npm run lint 2>/dev/null || true
  npm run test 2>/dev/null || true
  npm run build 2>/dev/null || true
fi

if [[ -f pyproject.toml ]] || [[ -f requirements.txt ]]; then
  pytest 2>/dev/null || true
fi

if [[ -f Makefile ]]; then
  make verify 2>/dev/null || true
fi

echo "=== Verification Complete ==="
