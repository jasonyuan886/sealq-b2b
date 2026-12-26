#!/usr/bin/env bash
# SealQ B2B static build — self-contained, no external downloads.
#
# History: the previous pipeline downloaded a signed ZIP from a third-party
# file store on every build. That URL expired on 2026-12-26 (HTTP 400), which
# would have blocked every future production deployment. The full production
# site now lives in ./site (vendored snapshot + subsequent edits) and is the
# single source of truth for deploys.
set -euo pipefail
cd "$(dirname "$0")"

rm -rf public
mkdir -p public
cp -R site/. public/

# Guard rails: a deploy must never publish obfuscated email links left behind by
# Cloudflare's email rewriting (they 404 when served directly by Vercel).
if grep -RIl 'cdn-cgi/l/email-protection' public >/dev/null 2>&1; then
  echo "BUILD-ERROR: Cloudflare email-obfuscation links remain in public/" >&2
  exit 1
fi

for f in index.html wholesale/index.html blog/index.html blog/posts.json sitemap.xml robots.txt llms.txt e482acbb55a0d7d3.txt; do
  if [ ! -s "public/$f" ]; then
    echo "BUILD-ERROR: required file missing or empty: $f" >&2
    exit 1
  fi
done

if command -v python3 >/dev/null 2>&1; then
  python3 tools/verify_site.py public
fi

echo "SealQ static build OK: $(find public -type f | wc -l) files"
