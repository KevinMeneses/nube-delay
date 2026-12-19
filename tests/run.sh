#!/bin/zsh
# Renderiza los casos en un REAPER PROPIO (-newinst) y verifica la respuesta. Uso: tests/run.sh
# Con -nonewinst el script correría en el REAPER del usuario (abre pestañas, renderiza ahí): nunca.
# FX: NUBE_FX (por defecto el instalado, "JS:Nube Delay/nube_delay.jsfx"); tests/dev.sh prueba la copia del worktree.
cd "$(dirname "$0")/.."
PY=${NUBE_PY:-python3}   # necesita numpy, scipy y soundfile
python3 tools/build.py >/dev/null || exit 1
mkdir -p tests/out
[ -f tests/signals/impulse.wav ] || $PY tests/make_signals.py
echo "${NUBE_FX:-JS:Nube Delay/nube_delay.jsfx}" > tests/out/fx.txt
python3 -c "import sys; sys.path.insert(0, 'src'); from presets import LIB; print(sum(len(i) for c, i in LIB))" > tests/out/npresets.txt
rm -f tests/out/log.txt
until mkdir /tmp/nube-reaper.lock 2>/dev/null; do sleep 5; done
trap 'rmdir /tmp/nube-reaper.lock 2>/dev/null' EXIT
/Applications/REAPER.app/Contents/MacOS/REAPER -newinst -nosplash "$PWD/tests/render_cases.lua" > tests/out/reaper.txt 2>&1 & RP=$!
sleep 3
if grep -q "activating running instance" tests/out/reaper.txt || ! ps -p $RP >/dev/null; then echo "ABORTADO: no hay REAPER propio"; exit 3; fi
for i in $(seq 1 900); do grep -q done tests/out/log.txt 2>/dev/null && break; ps -p $RP >/dev/null || break; sleep 1; done
sleep 2; ps -o command= -p $RP 2>/dev/null | grep -q "REAPER -newinst" && kill $RP
grep -q done tests/out/log.txt || { echo "REAPER no terminó (¿diálogo abierto?)"; exit 1; }
grep -i error tests/out/log.txt
[ -n "$NUBE_CASE" ] && exit 0
$PY tests/check.py
