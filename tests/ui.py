"""Ayudante para probar la interfaz con cliclick (ventana del FX en su tamaño por defecto, 1000 x 640 de área gráfica; copiado de Nube Verb).
Lo usa tests/ui_test.py, lanzado por tests/ui_run.sh: el REAPER es propio (-newinst) y responde los parámetros por
archivo (tests/ui_server.lua), así que nunca se habla con el REAPER del usuario."""
import subprocess, time, pathlib, re, os, math
_x, _y = (int(v) for v in os.environ.get("NUBE_WINPOS", "26,66").split(","))
WX, WY = _x, _y + 53            # esquina del área gráfica del FX (puntos), bajo la cabecera de REAPER
PID = os.environ.get("NUBE_PID", "")
WINID = os.environ.get("NUBE_WINID", "")
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tests/out"
def pt(x, y): return f"{round(WX + x)},{round(WY + y)}"
def cc(*args):
    """cliclick con una espera al final: si termina apenas manda el último evento, ese evento a veces se pierde (medido:
    el "soltar" no llegaba en 15 de 50 clics, el botón quedaba apretado y el clic siguiente no contaba; con espera, 0 de 25)"""
    subprocess.run(["cliclick", "-w", "60", *args, "w:150"], check=True); time.sleep(0.4)
def click(x, y):
    """clic con el botón apretado 80 ms"""
    if not is_front(): front(); cc(f"c:{pt(500, 5)}")      # alguien movió el foco: volver y activar la ventana
    p = pt(x, y); cc(f"m:{p}", f"dd:{p}", "w:80", f"du:{p}")
def is_front():
    r = subprocess.run(["osascript", "-e", 'tell application "System Events" to get unix id of first process whose frontmost is true'],
                       capture_output=True, text=True)
    return r.stdout.strip() == PID
def wheel(n): subprocess.run(["swift", str(ROOT / "tests/scroll.swift"), str(n)], check=True); time.sleep(0.4)
def front():
    subprocess.run(["osascript", "-e", f'tell application "System Events" to set frontmost of (first process whose unix id is {PID}) to true'])
    time.sleep(0.6)
def shot(path):
    subprocess.run(["screencapture", "-x", "-o", f"-l{WINID}", str(path)], check=True); return path
def dump():
    p = OUT / "dump.txt"; p.unlink(missing_ok=True); (OUT / "dump_req").write_text("1")
    for _ in range(60):
        if p.exists() and "done" in p.read_text(): return p.read_text().replace("done\n", "")
        time.sleep(0.1)
    return "(sin respuesta)"
def param(n):
    """valor formateado del slider n (1..26)"""
    m = re.search(rf"^{n} .*? = (.*)$", dump(), re.M); return m.group(1) if m else None
def drag(x0, y0, x1, y1, steps=8):
    cc(f"dd:{pt(x0, y0)}")
    for k in range(1, steps + 1): cc(f"m:{pt(x0 + (x1 - x0) * k / steps, y0 + (y1 - y0) * k / steps)}")
    cc(f"du:{pt(x1, y1)}")
# layout (ventana 1000x640): dy = 54, dh = 322, py = 386
PY = 386
STYLE = lambda k: (70 + k * 96 + 46, PY + 20)
KNOB = lambda i: (56 + i * 86, PY + 92)
SMALL = lambda i: (46 + i * 72, PY + 184)
DUCK = lambda i: (436 + i * 72, PY + 184)
FREEZE, TAP, SYNC = (938, PY + 20), (846, PY + 20), (753, PY + 20)
PRESETS, PREV, NEXT, ROUT, USE = (237, 22), (360, 22), (388, 22), (485, 22), (633, 22)
# 1.2: Centro y Tono cant. (fila de abajo, a la derecha del ducking); columna con Tono, R y Reverso
CENTRO, TONOCANT = (682, PY + 184), (754, PY + 184)
TONO, RFIG, REVERSO = (893, PY + 159), (893, PY + 185), (893, PY + 211)
GRAPH = (273, 215)
FW = min(322 * 1.25, (1000 - 96 - 90) * 0.40); FX0 = 1000 - 14 - 96 - 16 - FW
f2x = lambda f: FX0 + FW * math.log(f / 20) / math.log(1000)
PT_Y = 54 + 22 + (322 - 40) * 3 / 36
