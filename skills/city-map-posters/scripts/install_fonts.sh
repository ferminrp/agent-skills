#!/usr/bin/env bash
# Barlow (OFL) from the google/fonts repo into $CITY_POSTERS_WORKDIR/fonts
set -e
DIR="${CITY_POSTERS_WORKDIR:-./city-posters-work}/fonts"; mkdir -p "$DIR"; cd "$DIR"
for f in barlowcondensed/BarlowCondensed-Bold.ttf barlow/Barlow-Regular.ttf barlow/Barlow-Medium.ttf; do
  curl -sSLO "https://github.com/google/fonts/raw/main/ofl/$f"
done
ls -1 "$DIR"
