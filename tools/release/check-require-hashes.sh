#!/usr/bin/env bash
# Downloads every @require file that has a #sha256- hash in the userscript header and checks
# that the file still matches the hash. Exits 1 on a mismatch or a @require without a hash.
# Usage: check-require-hashes.sh <script.user.js>
set -euo pipefail
fail=0
while read -r url; do
  base="${url%%#*}"
  if [ "$base" = "$url" ]; then echo "no hash: $url"; fail=1; continue; fi
  want="${url#*#sha256-}"
  got="$(curl -fsSL "$base" | openssl dgst -sha256 -binary | base64 -w0)"
  if [ "$got" = "$want" ]; then echo "ok: $base"; else echo "MISMATCH: $base (header $want, file $got)"; fail=1; fi
done < <(sed -n 's#^// @require[[:space:]]\+##p' "$1")
exit $fail
