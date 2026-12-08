#!/usr/bin/env bash
# Lädt Kleinanzeigen-Suchergebnisse (Notebooks, 80–400 €, 30 km um 71067 Sindelfingen)
# Nutzung: tools/fetch.sh <zielordner> [seiten]
set -e
out=${1:-html}; pages=${2:-25}; mkdir -p "$out"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"
for p in $(seq 1 "$pages"); do
  if [ "$p" = 1 ]; then u="https://www.kleinanzeigen.de/s-notebooks/71067/preis:80:400/c278l8992r30"
  else u="https://www.kleinanzeigen.de/s-notebooks/71067/preis:80:400/seite:$p/c278l8992r30"; fi
  curl -sS -A "$UA" -H "Accept-Language: de-DE" "$u" -o "$out/p$(printf %02d "$p").html"; sleep 1.5
done
# danach: python3 tools/parse.py <zielordner> ads.json && python3 tools/score.py ads.json scored.json
