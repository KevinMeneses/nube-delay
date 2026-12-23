"""Fuentes para escuchar las tandas de presets (tests/signals/f_*.wav): un tramo de "Nube baja" (150 BPM, sol# menor).
f_voz = la voz seca (Media/voz_sola_seca.wav, que va 12.97 s adelantada respecto de la canción: medido por envolvente
contra mezcla − instrumental, corr 0.4–0.6 en todos los tramos); f_inst = la instrumental en el mismo tramo (en el demo
suena seca en otra pista). Tramo: compases 42–51 de la canción (67.2–83.2 s), con el final de una frase y su hueco
(78.2–81.4 s) para oír los ecos; la voz se corta a 81.2 s y quedan 3 s de silencio para la cola.
Uso: python tests/make_fuentes.py   (numpy, soundfile)"""
import pathlib
import numpy as np, soundfile as sf

SR = 48000; CB = pathlib.Path.home() / "Music/ClaudeBeats"
OUT = pathlib.Path(__file__).parent / "signals"
LAG = 12.97; T0, T1, VEND = 67.2, 83.2, 81.2
v, _ = sf.read(CB / "Media/voz_sola_seca.wav", always_2d=True)
m, _ = sf.read(CB / "Mezcla/nube_baja_mezcla_premaster.wav", always_2d=True)
ins, _ = sf.read(CB / "Mezcla/nube_baja_mezcla_premaster_instrumental.wav", always_2d=True)
seg = lambda x, a, b: x[int(a * SR):int(b * SR)].copy()
voz = seg(v, T0 + LAG, T1 + LAG); bg = seg(ins, T0, T1)
k = int((VEND - T0) * SR); f = int(0.05 * SR); voz[k - f:k] *= np.linspace(1, 0, f)[:, None]; voz[k:] = 0
f = int(1.6 * SR); bg[-f:] *= np.linspace(1, 0, f)[:, None]
# nivel: la voz como en la mezcla (RMS de mezcla − instrumental en el tramo)
res = seg(m, T0, T1) - seg(ins, T0, T1); voz *= np.sqrt(np.mean(res ** 2) / np.mean(voz[:k] ** 2))
tail = np.zeros((3 * SR, 2)); g = 10 ** (-3 / 20) / np.abs(voz + bg).max()
for name, x in (("f_voz", voz), ("f_inst", bg)):
    sf.write(OUT / f"{name}.wav", (np.concatenate([x, tail]) * g).astype(np.float32), SR, subtype="FLOAT")
print("ok f_voz, f_inst")
