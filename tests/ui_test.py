"""Pruebas de la interfaz con el mouse. Correr con tests/ui_run.sh (REAPER propio; mueve el mouse de verdad)."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ui import *
fails = 0
def check(name, got, want):
    global fails
    ok = (want(got) if callable(want) else got == want); fails += not ok
    print(f"{'OK ' if ok else 'MAL'} {name:46s} {got!r}")
def num(s):
    """primer número del valor formateado; los textos sin número (Apagado...) cuentan como 0"""
    m = re.search(r"-?\d+(\.\d+)?", s or ""); return float(m.group()) if m else (0.0 if s else float("nan"))
def menu(xy, downs):
    cc(f"c:{pt(*xy)}"); time.sleep(0.6); cc(*(["kp:arrow-down"] * downs), "kp:return")

front(); cc(f"c:{pt(500, 5)}")                            # foco en la ventana del FX
check("arranca con Voz rap (ping-pong, 1/8.)", (param(6), param(2)), ("Ping-pong", "1/8."))
cc(f"c:{pt(*STYLE(1))}"); check("clic en Cinta", param(7), "Cinta")
cc(f"c:{pt(*SYNC)}"); check("A tempo apagado", param(2), "Apagado")
x, y = KNOB(0); t0 = num(param(1)); drag(x, y, x, y - 40)
check("arrastrar Tiempo (ms) sube", num(param(1)), lambda v: v > t0 * 1.3)
cc(f"dc:{pt(x, y)}"); check("doble clic en Tiempo = 375 ms", num(param(1)), 375.0)
cc(f"c:{pt(*SYNC)}"); check("A tempo vuelve a 1/8.", param(2), "1/8.")
cc(f"m:{pt(x, y)}"); wheel(1); check("rueda sobre Tiempo: una figura más", param(2), "1/4")
f0 = num(param(4)); drag(*GRAPH, GRAPH[0], GRAPH[1] - 50)
check("arrastrar en los ecos sube el feedback", num(param(4)), lambda v: v > f0 + 10)
x = f2x(num(param(8))); drag(x, PT_Y, x + 40, PT_Y)
check("arrastrar el punto grave a la derecha", num(param(8)), lambda v: v > 450)
x, y = DUCK(0); d0 = num(param(15)); drag(x, y, x, y - 30)
check("arrastrar Ducking sube", num(param(15)), lambda v: v > d0 + 1)
for _ in range(4): subprocess.run(["cliclick", f"c:{pt(*TAP)}"]); time.sleep(0.5)
time.sleep(0.3); check("Tap x4 cada ~0.5 s → ~500 ms", (param(2), num(param(1))), lambda v: v[0] == "Apagado" and 420 < v[1] < 640)
cc(f"c:{pt(*FREEZE)}"); check("Freeze encendido", param(18), "Encendido")
cc(f"c:{pt(*FREEZE)}"); check("Freeze apagado", param(18), "Apagado")
menu(USE, 3); check("menú Uso → Paralelo", param(19), lambda v: v.startswith("Paralelo"))
menu(USE, 2); check("menú Uso → Envío", param(19), lambda v: v.startswith("Envio"))
menu(USE, 1); check("menú Uso → Inserto", param(19), "Inserto")
menu(ROUT, 3); check("menú Ruteo → Mono", param(6), "Mono")
# 1.2
x, y = CENTRO; drag(x, y, x, y + 60); check("Centro baja", num(param(25)), lambda v: v < 80)
cc(f"dc:{pt(x, y)}"); check("doble clic en Centro = 100 %", num(param(25)), 100.0)
menu(TONO, 2); check("menú Tono → +12", param(23), lambda v: v.startswith("+12"))
x, y = TONOCANT; drag(x, y, x, y - 50); check("Tono cant. sube", num(param(24)), lambda v: v > 60)
menu(RFIG, 9); check("menú R → 1/8.", param(26), "1/8.")
cc(f"c:{pt(*REVERSO)}"); check("Reverso encendido", param(22), "Encendido")
time.sleep(1.0); shot(OUT / "ui_delay_12.png"); front(); cc(f"c:{pt(500, 5)}")
cc(f"c:{pt(*REVERSO)}"); check("Reverso apagado", param(22), "Apagado")
menu(TONO, 1); check("menú Tono → Apagado", param(23), "Apagado")
menu(RFIG, 1); check("menú R → igual que L", param(26), lambda v: v.startswith("Igual"))
# presets: menú por categoría y flechas
cc(f"c:{pt(*PRESETS)}"); time.sleep(0.6); cc("kp:arrow-down", "kp:arrow-right", "kp:return")
check("menú Presets → Voz → negra con ducking", (param(7), num(param(15)), param(2)), ("Cinta", 8.0, "1/4"))
cc(f"c:{pt(*NEXT)}"); check("flecha > → Voz rap (1/8. ping-pong)", (param(6), param(2)), ("Ping-pong", "1/8."))
cc(f"c:{pt(*PREV)}"); cc(f"c:{pt(*PREV)}")
check("flecha < dos veces → Por defecto (Digital 1/4)", (param(7), param(2), param(6)), ("Digital", "1/4", "Estereo"))
print("FALLAS:", fails)
sys.exit(1 if fails else 0)
