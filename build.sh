#!/usr/bin/env bash
LOG=build-diagnostic.txt
: > "$LOG"
echo "python3=$(command -v python3 || echo missing)" >> "$LOG"
echo "curl=$(command -v curl || echo missing)" >> "$LOG"
URL='https://www.kimi.com/apiv2-files/sign-obj/kimi-fs%2Ffiles%2Fblob%2Fed6dd91f99b4a046ba9614e3607237e3bf203d4b23009164c40cf57f3c75117e?filename=sealq-site-deploy.zip&sig=pSbggl2wLcyxN_PNlm6Qf08TxGucpSZkWkw33LjtfQE=&t=o'
curl -sS -fL "$URL" -o /tmp/sealq-site.zip 2>> "$LOG"
echo "curl_exit=$?" >> "$LOG"
if [ -f /tmp/sealq-site.zip ]; then
  sha256sum /tmp/sealq-site.zip >> "$LOG" 2>&1
  python3 -m zipfile -e /tmp/sealq-site.zip . >> "$LOG" 2>&1
  echo "unzip_exit=$?" >> "$LOG"
fi
exit 0
