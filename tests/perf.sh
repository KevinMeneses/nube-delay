#!/bin/zsh
# CPU en un REAPER propio (-newinst; no toca el REAPER del usuario). Resultado en tests/out/perf.txt.
cd "$(dirname "$0")/.."
mkdir -p tests/out; echo "${NUBE_FX:-JS:Nube Delay/nube_delay.jsfx}" > tests/out/fx.txt
until mkdir /tmp/nube-reaper.lock 2>/dev/null; do sleep 5; done
trap 'rmdir /tmp/nube-reaper.lock 2>/dev/null' EXIT
rm -f tests/out/perf.txt
/Applications/REAPER.app/Contents/MacOS/REAPER -newinst -nosplash "$PWD/tests/perf.lua" > tests/out/reaper.txt 2>&1 & RP=$!
sleep 3; grep -q "activating running instance" tests/out/reaper.txt && { echo "ABORTADO: el script fue a otro REAPER"; exit 1; }
for i in $(seq 1 600); do grep -q done tests/out/perf.txt 2>/dev/null && break; sleep 1; done
sleep 2; ps -o command= -p $RP 2>/dev/null | grep -q "REAPER -newinst" && kill $RP
cat tests/out/perf.txt
