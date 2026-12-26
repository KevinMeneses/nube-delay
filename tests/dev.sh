#!/bin/zsh
# Copia de prueba del worktree en REAPER ("Nube Delay Dev", Effects/Nube Delay Dev/nube_delay.jsfx) y corre un script de
# pruebas contra ella. Uso: tests/dev.sh [run.sh|demos.sh|...] (por defecto run.sh). Borrar la carpeta al unir.
cd "$(dirname "$0")/.."
python3 tools/build.py >/dev/null || exit 1
D="$HOME/Library/Application Support/REAPER/Effects/Nube Delay Dev"; mkdir -p "$D"
sed "1s/^desc:Nube Delay - /desc:Nube Delay Dev - /" nube_delay.jsfx > "$D/nube_delay.jsfx"
NUBE_FX="JS:Nube Delay Dev/nube_delay.jsfx" exec zsh "tests/${1:-run.sh}" "${@:2}"
