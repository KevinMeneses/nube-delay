#!/bin/zsh
# Renders para escuchar presets en un REAPER PROPIO. Uso: tests/demo_presets.sh CARPETA FUENTE "preset" ["preset"...]
# FUENTE = archivo de tests/signals sin .wav (voz = vocal). "seca" = sin el FX. Prefijo "REF " en el nombre del archivo
# para los presets de la versión anterior (ponerlos con "REF:nombre"). FX: NUBE_FX (tests/dev.sh lo pone).
# Fuente propia de un preset: "@fuente:nombre". "a+b" = a pasa por el FX y b suena seca en otra pista (fondo).
cd "$(dirname "$0")/.."
DIR=$1; SRC=$2; shift 2
python3 tools/build.py >/dev/null || exit 1
echo "${NUBE_FX:-JS:Nube Delay/nube_delay.jsfx}" > tests/out/fx.txt
python3 - "$DIR" "$SRC" "$@" > tests/out/demo.txt <<'PY' || exit 1
import sys; sys.path.insert(0, "src"); from presets import LIB
idx = {nm: i for i, nm in enumerate([n for c, it in LIB for n, _ in it], 1)}
d, src, *names = sys.argv[1:]; print(d)
for k, nm in enumerate(names, 1):
    s = src
    if nm.startswith("@"): s, nm = nm[1:].split(":", 1)
    ref = nm.startswith("REF:"); nm = nm[4:] if ref else nm
    n = 0 if nm == "seca" else idx[nm]
    print(f"{n}|{s}|{k:02d} - {'REF ' if ref else ''}{nm}")
PY
rm -f tests/out/demo_log.txt
until mkdir /tmp/nube-reaper.lock 2>/dev/null; do sleep 5; done
trap 'rmdir /tmp/nube-reaper.lock 2>/dev/null' EXIT
/Applications/REAPER.app/Contents/MacOS/REAPER -newinst -nosplash "$PWD/tests/demo_presets.lua" > tests/out/reaper.txt 2>&1 & RP=$!
sleep 3
if grep -q "activating running instance" tests/out/reaper.txt || ! ps -p $RP >/dev/null; then echo "ABORTADO: no hay REAPER propio"; exit 3; fi
for i in $(seq 1 900); do grep -q done tests/out/demo_log.txt 2>/dev/null && break; ps -p $RP >/dev/null || break; sleep 1; done
sleep 2; ps -o command= -p $RP 2>/dev/null | grep -q "REAPER -newinst" && kill $RP
grep -q done tests/out/demo_log.txt || { echo "REAPER no terminó"; exit 1; }
grep -v done tests/out/demo_log.txt
