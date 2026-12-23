#!/bin/zsh
# Pruebas de la interfaz con el mouse (cliclick) en un REAPER PROPIO (-newinst). Mueve el mouse de verdad: no tocar
# la Mac mientras corre (~2 min). Uso: tests/dev.sh ui_run.sh (o NUBE_FX=... tests/ui_run.sh)
cd "$(dirname "$0")/.."
PY=${NUBE_PY:-python3}
mkdir -p tests/out; echo "${NUBE_FX:-JS:Nube Delay/nube_delay.jsfx}" > tests/out/fx.txt
python3 -c "import sys; sys.path.insert(0, 'src'); from presets import LIB; n = [x for c, i in LIB for x, _ in i]; print(n.index('Voz rap - 1/8 con puntillo ping-pong') + 1)" > tests/out/ui_preset.txt
# espera a que nadie use la Mac (30 s sin teclado ni mouse, hasta 30 min): si se usa durante la prueba, los clics se pierden
for i in $(seq 1 360); do [ $(ioreg -c IOHIDSystem | awk '/HIDIdleTime/ {print int($NF/1000000000); exit}') -ge 30 ] && break; sleep 5; done
until mkdir /tmp/nube-reaper.lock 2>/dev/null; do sleep 5; done
rm -f tests/out/ui.txt tests/out/dump_req tests/out/dump.txt
/Applications/REAPER.app/Contents/MacOS/REAPER -newinst -nosplash "$PWD/tests/ui_server.lua" > tests/out/reaper.txt 2>&1 & RP=$!
trap 'ps -o command= -p $RP 2>/dev/null | grep -q "REAPER -newinst" && kill $RP; rmdir /tmp/nube-reaper.lock 2>/dev/null' EXIT
sleep 3; grep -q "activating running instance" tests/out/reaper.txt && { echo "ABORTADO: el script fue a otro REAPER"; exit 1; }
for i in $(seq 1 40); do grep -q done tests/out/ui.txt 2>/dev/null && break; sleep 1; done; sleep 3
# posición de la ventana del FX (esquina superior izquierda, en puntos) y su id para capturas
POS=$(osascript -e "tell application \"System Events\" to get position of (first window of (first process whose unix id is $RP) whose name starts with \"JS:\")" | tr -d ' ')
swiftc -O tests/winid.swift -o tests/out/winid 2>/dev/null
NUBE_PID=$RP NUBE_WINPOS=$POS NUBE_WINID=$(tests/out/winid $RP) $PY tests/ui_test.py
