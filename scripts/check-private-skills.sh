#!/bin/sh
# Fail if a non-allowlisted skill leaks into the public repo.
# Public skills are exported from the private canonical repo by allowlist only.
set -e
cd "$(dirname "$0")/.."
for d in skills/*/; do
  name=$(basename "$d")
  grep -qx "$name" public-allowlist.txt || { echo "NON-ALLOWLISTED SKILL LEAK: skills/$name"; exit 1; }
done
echo OK
