#!/usr/bin/env bash
# Fetch the brand fonts (all SIL Open Font License) into ./fonts (or the folder given as $1).
set -e
D="${1:-fonts}"; mkdir -p "$D"
base="https://raw.githubusercontent.com/google/fonts/main/ofl"
curl -sSL -o "$D/Geist[wght].ttf"              "$base/geist/Geist%5Bwght%5D.ttf"
curl -sSL -o "$D/Inter[opsz,wght].ttf"         "$base/inter/Inter%5Bopsz%2Cwght%5D.ttf"
curl -sSL -o "$D/CrimsonPro-Italic[wght].ttf"  "$base/crimsonpro/CrimsonPro-Italic%5Bwght%5D.ttf"
curl -sSL -o "$D/SpecialElite-Regular.ttf"     "$base/specialelite/SpecialElite-Regular.ttf"
ls -la "$D"
