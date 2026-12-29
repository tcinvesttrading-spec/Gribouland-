#!/bin/bash
# Met la vidéo et le Short d'un épisode au bon rythme, directement dans sa publication GitHub.
# L'original est gardé à côté (video_HD_avant.mp4, short_avant.mp4). Un épisode déjà ralenti n'est jamais repris deux fois.
# Usage : bash outils/ralentir.sh 2017
set -e
N="$1"; TAG="ep-$N"; ICI="$(cd "$(dirname "$0")" && pwd)"; D="$(mktemp -d)"; cd "$D"
gh release download "$TAG" -p rythme.json 2>/dev/null || echo '{}' > rythme.json
V=2   # version du rythme : 1 = voix étirée (abandonnée), 2 = voix intacte, pauses seulement
VA=$(jq -r '.v // (if length > 0 then 1 else 0 end)' rythme.json)
for F in video_HD short; do
  gh release download "$TAG" -p "$F.mp4" --clobber || { echo "$N $F : absent"; continue; }
  # réglé avec l'ancien rythme : on repart de l'original gardé à côté
  if [ "$VA" = 1 ] && [ "$(jq -r --arg f "$F" '.[$f] // ""' rythme.json)" = "$(sha256sum "$F.mp4" | cut -d' ' -f1)" ]; then
    gh release download "$TAG" -p "${F}_avant.mp4" --clobber || { echo "$N $F : original introuvable"; exit 1; }; mv "${F}_avant.mp4" "$F.mp4"; fi
  A=$(sha256sum "$F.mp4" | cut -d' ' -f1)
  if [ "$(jq -r --arg f "$F" '.[$f] // ""' rythme.json)" = "$A" ]; then echo "$N $F : déjà au bon rythme"; continue; fi
  if [ "$F" = short ]; then MAX="--max 88"; else MAX=""; fi
  # version refaite à la main (branche « remplace ») : elle prend la place, sinon on règle les pauses
  if [ "$F" = video_HD ] && curl -sfL -o lent.mp4 "https://raw.githubusercontent.com/$GH_REPO/remplace/$N.mp4" && ffprobe -v error lent.mp4; then echo "$N : version refaite"
  else
    python3 "$ICI/ralentir.py" "$F.mp4" lent.mp4 $MAX --carte carte.json
    # leçon que le robot vient de fabriquer : on pose le tableau animé ; au moindre doute, l'ancien tableau reste
    if [ "$F" = video_HD ] && [ -n "$EPDIR" ] && [ -f "$EPDIR/script.json" ] && [ -f "$EPDIR/timing.json" ] && [ "$(jq -r .n "$EPDIR/script.json")" = "$N" ]; then
      if python3 "$ICI/tableau.py" lent.mp4 carte.json "$EPDIR/script.json" "$EPDIR/timing.json" anime.mp4 && [ -s anime.mp4 ]; then mv anime.mp4 lent.mp4; echo "$N : tableau animé posé"; else echo "$N : ancien tableau gardé"; fi
    fi
  fi
  cp "$F.mp4" "${F}_avant.mp4"; gh release upload "$TAG" "${F}_avant.mp4" --clobber
  mv lent.mp4 "$F.mp4"; B=$(sha256sum "$F.mp4" | cut -d' ' -f1)
  jq --arg f "$F" --arg b "$B" --argjson v "$V" '.[$f]=$b | .v=$v' rythme.json > r2.json && mv r2.json rythme.json
  gh release upload "$TAG" "$F.mp4" rythme.json --clobber
  echo "$N $F : réglé"
done
