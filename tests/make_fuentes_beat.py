"""(Tanda 2 de Nube Delay, copiado de Nube Verb) Fuentes para escuchar las tandas de presets (tests/signals/f_*.wav), con las muestras secas de Nube Sampler.
Beat trap a 140 BPM: 4 compases + un golpe final + 3 s de silencio para oír la cola. Partes separadas (snare, hats,
kick, 808) y los "fondos" (el resto del beat, que en el demo suena seco en otra pista). Todas con la misma escala.
Uso: python tests/make_fuentes_beat.py; demos con NUBE_BPM=140   (numpy, scipy, soundfile)"""
import pathlib
import numpy as np, soundfile as sf, scipy.signal as sg

SR = 48000
LIB = pathlib.Path.home() / "Music/NubeSampler/samples/Nube"
OUT = pathlib.Path(__file__).parent / "signals"
STEP = 60 / 140 / 4                       # semicorchea
N = int((4 * 16 * STEP + 16 * STEP + 3) * SR)


def smp(name):
    x, sr = sf.read(LIB / f"{name}.wav", always_2d=True); assert sr == SR
    return x


def pitch(x, st):
    return sg.resample(x, int(len(x) / 2 ** (st / 12)), axis=0) if st else x


def put(buf, x, step, g=1.0, length=None):
    i = int(round(step * STEP * SR))
    if length is not None:                                   # corta (808 monofónico) con 5 ms de salida
        n = min(len(x), int(length * STEP * SR)); x = x[:n].copy(); f = min(n, int(0.005 * SR))
        x[n - f:] *= np.linspace(1, 0, f)[:, None]
    n = min(len(x), len(buf) - i); buf[i:i + n] += g * x[:n]


kick, snare, clap, hat, rim, b808 = (smp(n) for n in ("Bateria - Kick", "Bateria - Snare", "Bateria - Clap",
                                                     "Bateria - Hat cerrado", "Bateria - Rim", "Bajo - 808 C2"))
P = {k: np.zeros((N, 2)) for k in ("kick", "snare", "hats", "b808")}
KICK = [0, 3, 10]
NOTES = [0, 0, 3, -2]                                         # Do, Do, Mib, Sib (semitonos sobre C2)
for bar in range(4):
    o = bar * 16
    for k in KICK + ([14] if bar % 2 else []):
        put(P["kick"], kick, o + k)
    put(P["snare"], snare, o + 8); put(P["snare"], clap, o + 8, 0.8)
    for s in range(0, 16, 2):
        put(P["hats"], hat, o + s, 0.55 if s % 4 else 0.7)
    if bar % 2:                                               # redoble de hats al final de los compases pares
        for s in (13, 15): put(P["hats"], hat, o + s, 0.45)
        put(P["snare"], rim, o + 15, 0.5)
    ks = KICK + ([14] if bar % 2 else [])
    for j, k in enumerate(ks):
        nxt = ks[j + 1] if j + 1 < len(ks) else 16
        put(P["b808"], pitch(b808, NOTES[bar]), o + k, 0.9, length=nxt - k)
# golpe final: todo junto una vez
put(P["kick"], kick, 64); put(P["snare"], snare, 64); put(P["snare"], clap, 64, 0.8); put(P["hats"], hat, 64, 0.7)
put(P["b808"], b808, 64, 0.9)

# balance de mezcla trap por pico de cada parte (las muestras vienen a niveles muy distintos: sin esto el 808 tapa la
# cola de la snare: el 808 sostenido la enmascara)
for name, pk in (("kick", -3), ("snare", -2), ("hats", -14), ("b808", -9)):
    P[name] *= 10 ** (pk / 20) / np.abs(P[name]).max()
mix = sum(P.values()); k = 10 ** (-3 / 20) / np.abs(mix).max()
def save(name, x): sf.write(OUT / f"{name}.wav", (x * k).astype(np.float32), SR, subtype="FLOAT")
save("f_beat", mix)
for name, x in P.items():
    save(f"f_{name}", x)
    save(f"f_sin_{name}", mix - x)                            # fondo: el beat sin esa parte
print("ok", sorted(p.name for p in OUT.glob("f_*.wav")))

# ---- instrumentos (tanda 3): keys, guitarra, kalimba. Cada una termina con 3 s de silencio
def inst(name, x):
    x = np.concatenate([x, np.zeros((3 * SR, 2))]); x *= 10 ** (-6 / 20) / np.abs(x).max()
    sf.write(OUT / f"{name}.wav", x.astype(np.float32), SR, subtype="FLOAT")

rh = smp("Keys - Rhodes C4")                                  # acordes Am7 Fmaj7 C G (1.7 s cada uno, rasgueo de 15 ms)
CH = [[-3, 0, 4, 7], [-7, -3, 0, 4], [-12, -5, 0, 4], [-5, -1, 2, 7]]
keys = np.zeros((int(4 * 1.7 * SR) + len(rh), 2))
for c, ch in enumerate(CH):
    for j, st in enumerate(ch):
        n = pitch(rh, st)[:int(1.65 * SR)].copy(); f = int(0.03 * SR); n[-f:] *= np.linspace(1, 0, f)[:, None]
        i = int((c * 1.7 + j * 0.015) * SR); keys[i:i + len(n)] += 0.7 * n
inst("f_keys", keys[:int(4 * 1.7 * SR)])
inst("f_guitarra", smp("Guitarra - Arpegio 90 BPM 2 compases"))
ka = smp("Kalimba C5"); E = 60 / 90 / 2                       # corcheas a 90 BPM
MEL = [0, 3, 7, 10, 7, 3, 5, 2, 0, 3, 7, 12, 10, 7, 5, 3]
kal = np.zeros((int(len(MEL) * E * SR) + len(ka), 2))
for j, st in enumerate(MEL):
    i = int(j * E * SR); n = pitch(ka, st - 12)[:int(1.5 * SR)].copy(); f = int(0.05 * SR); n[-f:] *= np.linspace(1, 0, f)[:, None]
    kal[i:i + len(n)] += 0.6 * n
inst("f_kalimba", kal[:int(len(MEL) * E * SR) + SR])
print("ok instrumentos")


# ---- ambientes (tanda 4): pad, golpes sueltos y coros, con 6 s de silencio para las colas largas
def amb(name, x):
    x = np.concatenate([x, np.zeros((6 * SR, 2))]); x *= 10 ** (-6 / 20) / np.abs(x).max()
    sf.write(OUT / f"{name}.wav", x.astype(np.float32), SR, subtype="FLOAT")

def chords(s0, chs, dur, att=0.0):
    y = np.zeros((int(len(chs) * dur * SR), 2))
    for c, ch in enumerate(chs):
        for st in ch:
            n = pitch(s0, st)
            n = np.resize(n, (int(dur * SR), 2)) if len(n) < dur * SR else n[:int(dur * SR)].copy()
            f = int(0.15 * SR); n[-f:] *= np.linspace(1, 0, f)[:, None]
            if att: a = int(att * SR); n[:a] *= np.linspace(0, 1, a)[:, None]
            i = int(c * dur * SR); y[i:i + len(n)] += 0.5 * n
    return y

PADCH = [[0, 4, 7], [-3, 0, 4], [-7, -3, 0], [-5, -1, 2]]       # C Am F G (sobre C3)
amb("f_pad", chords(smp("Pad - Nube C3"), PADCH, 2.0, 0.2))
g = np.zeros((int(5 * SR), 2)); st = chords(rh, [[-3, 0, 4, 7]], 0.6); g[:len(st)] += st; g[int(2.5 * SR):int(2.5 * SR) + len(st)] += chords(rh, [[-7, -3, 0, 4]], 0.6)
amb("f_golpes", g)
amb("f_aah", chords(smp("Vocal - Aah C4"), [[-12, -5, 0], [-15, -8, -3], [-19, -12, -7], [-17, -10, -5]], 2.0, 0.1))
print("ok ambientes")

