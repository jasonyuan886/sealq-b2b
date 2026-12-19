#!/usr/bin/env bash
set -euo pipefail
rm -rf public
mkdir -p public
URL='https://www.kimi.com/apiv2-files/sign-obj/kimi-fs%2Ffiles%2Fblob%2Fed6dd91f99b4a046ba9614e3607237e3bf203d4b23009164c40cf57f3c75117e?filename=sealq-site-deploy.zip&sig=pSbggl2wLcyxN_PNlm6Qf08TxGucpSZkWkw33LjtfQE=&t=o'
curl -fL "$URL" -o /tmp/sealq-site.zip
echo 'ed6dd91f99b4a046ba9614e3607237e3bf203d4b23009164c40cf57f3c75117e  /tmp/sealq-site.zip' | sha256sum -c -
python3 -m zipfile -e /tmp/sealq-site.zip public
rm -rf public/api public/.git
cp -f overrides/images/*.webp public/images/
python3 overrides/patch.py
cp -f overrides/images/demo-poster.jpg public/images/ 2>/dev/null || true
mkdir -p public/videos
cp -f overrides/videos/*.mp4 public/videos/
