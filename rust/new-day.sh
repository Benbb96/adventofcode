#!/usr/bin/env bash
# Crée le jour à partir du template : ./new-day.sh [jour] [année]
# Sans argument : jour et année courants, heure de New York (publication des puzzles).
set -euo pipefail
cd "$(dirname "$0")"

day=${1:-$(TZ=America/New_York date +%-d)}
year=${2:-$(TZ=America/New_York date +%Y)}
name=$(printf '%d_%02d' "$year" "$day")
file="src/bin/$name.rs"

if [[ -e $file ]]; then
    echo "$file existe déjà"
    exit 1
fi

sed -e "s/{{YEAR}}/$year/" -e "s/{{DAY}}/$day/" template.rs > "$file"
echo "Créé : $file"
echo "  cargo run --release --bin $name"
echo "  cargo test --bin $name"
