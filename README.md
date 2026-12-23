<!-- en -->
# Nube Delay

A free delay for [REAPER](https://www.reaper.fm), written as a JSFX (macOS / Windows / Linux), part of the
[Nube plugins](https://github.com/KevinMeneses/nube-plugins).

![Nube Delay](docs/captura.png)

5 styles (Digital, Tape, Analog BBD, Lo-fi, Diffuse), ms or tempo-synced with tap, stereo / ping-pong / mono, right-channel offset or its own note value, feedback with in-loop filters, saturation, modulation, diffusion, width, sides-only echoes, **reverse** echoes, **pitch shift in the feedback loop** (each repeat goes up or down an octave, fifth or fourth), ducking, freeze, insert / send / parallel modes and 49 presets in categories. Zero latency, ~2 % CPU.

**Install** — with [ReaPack](https://reapack.com): *Extensions → ReaPack → Import repositories*, paste
`https://github.com/KevinMeneses/nube-plugins/raw/main/index.xml`, then install **Nube Delay**. Or copy `nube_delay.jsfx`
into `REAPER/Effects/Nube Delay/` (on macOS `./install.sh` links it). It shows up as **JS: Nube Delay**. The interface is in Spanish.

**How it was made** — designed and built with [Claude Code](https://claude.com/claude-code). Since an AI can't
listen, every feature is verified by rendering test cases inside REAPER and comparing them with the theory
(`tests/run.sh`), plus mouse-driven UI tests (`tests/ui_run.sh`). Every test runs in its own REAPER instance.

**License** — GPL-3.0-or-later (see `LICENSE`).

---

## Español
Delay para REAPER (JSFX, macOS/Windows/Linux), hermano de [Nube Verb](https://github.com/KevinMeneses/nube-verb) y los demás Nube.

![Nube Delay](docs/captura.png)

- **5 estilos**: **Digital** (limpio y exacto), **Cinta** (cada repetición más oscura y tibia, wow y flutter, el
  tiempo se desliza como cinta), **Analógico** (BBD: oscuro, suave, algo de chorus), **Lo-fi** (banda de teléfono,
  menos bits y muestreo) y **Difuso** (los ecos se desenfocan hacia reverb).
- **Tiempo** en ms (1 ms–2 s) o **a tempo** (1/32 a 1/1 con tresillos y puntillos, sigue el BPM) y **Tap**.
- **Ruteo**: estéreo, **ping-pong** (los ecos saltan L-R) o mono. **Desfase R** ±50 % (abre la imagen; +50 % = doble
  ancho tipo Haas) o **R a tempo**: una figura propia para el lado derecho (L 1/4 y R 1/8. = patrón entre los lados).
- **Feedback** 0–100 %, **filtros en el lazo** (corte grave y agudo: cada repetición se filtra otra vez),
  **saturación**, **modulación** con velocidad, **difusión**, **ancho** 0–200 %.
- **Ducking**: el eco baja mientras cantas y vuelve en los silencios (umbral y recuperación).
- **Reverso** (1.2): cada eco suena al revés, en tramos del largo del tiempo (hasta 2 s): crece y se corta.
- **Tono en el lazo** (1.2): +12, +7, +5, −5, −7 o −12 semitonos con cantidad. El primer eco sale igual y cada vuelta
  sube o baja (ecos que suben una octava, espirales de quintas, shimmer).
- **Centro** (1.2): 0 % = los ecos solo a los lados; la voz queda limpia al centro y en mono los ecos desaparecen.
- **Freeze**: repite para siempre lo que está sonando. **Uso**: inserto, envío (100 % eco) o **paralelo** (la seca
  queda entera y la perilla, "Eco", solo sube los ecos: como un envío sin crear buses).
- **Presets** (49) en un menú por categorías, con el nombre del cargado y flechas < > para pasar de uno a otro.
- Gráficas: **patrón de ecos** (cada barra es una repetición, arriba L y abajo R; arrastra izquierda/derecha =
  tiempo, arriba/abajo = feedback) y **tono de los ecos** (primer y tercer eco; los puntos de corte se arrastran).
- Sin latencia. CPU: ~2.1 % de un núcleo por instancia en el peor caso de la 1.1, ~2.8 % con reverso y tono.

## Instalar

```sh
./install.sh
```

Crea un enlace en `~/Library/Application Support/REAPER/Effects/Nube Delay/`. En REAPER aparece como **JS: Nube Delay**.

## Presets

**Voz** (18): Voz - negra con ducking (cinta) · Voz rap - 1/8 con puntillo ping-pong · Voz trap - 1/4 ping-pong con ducking · Voz drill - 1/8 tresillo · Voz - retorno negra (envio) · Eco de final de frase (1/2 envio) · Throw de voz lejano (1/4. envio) · Slapback (rap 90s) · Doblador corto (chorus de voz) · Voz trap - 1/4 solo lados (voz limpia al centro) · Voz - L 1/4 y R 1/8. (patron entre lados) · Voz drill - 1/8T ping-pong a los lados · Doble solo lados (ancho y compatible mono) · Voz reversa - 1/4 (chupa hacia la frase) · Reverso largo - throw de final (1/2 envio) · Eco que sube una octava (trap melodico) · Eco que baja una octava (oscuro) · Voz cielo - +12 difuso (envio)

**Instrumentos** (7): Guitarra / pluck - 1/8. ancho · Rhodes / keys - cinta suave · Pluck / kalimba - 1/8 ping-pong que sube (+12) · Keys - L 1/4. y R 1/4 (ancho ritmico) · Guitarra - 1/8. solo lados · Guitarra - reverso de ambiente (envio) · Kalimba / campana - quintas que suben (envio)

**Batería** (7): Snare - eco 1/16 (trap) · Hi-hat - 1/32 brillo · Snare - 1/8T ping-pong (relleno) · Snare - reverso de 1/4 (envio) · Snare dub que baja (cinta envio) · Clap - slap ancho solo lados · Hi-hats - L 1/16 y R 1/8T (rebote)

**Carácter y efectos** (16): Dub / dancehall (feedback alto) · Cinta vieja · Analogico oscuro (BBD) · Lo-fi / telefono · Radio en la pared (lo-fi 1/4) · Doble ancho (Haas) · Ambient difuso (pads) · Pad - nube difusa (envio) · Textura casi infinita (envio) · Dub de dos tiempos (L 1/4. y R 1/8) · Reverso psicodelico (cinta) · Espiral de quintas (envio) · Escalera que baja (octavas abajo envio) · Shimmer de octava (pads envio) · Textura reversa casi infinita (envio) · Lo-fi al reves (cassette envio)

Y **Por defecto** (Digital 1/4, 35 %, 25 %). Los de la 1.1 suenan igual que antes; los nuevos de la 1.2 van casi todos
en Paralelo o Envío.

## Pruebas

- `tests/run.sh` (REAPER propio, `-newinst`): 88 renders (a 120 BPM), 104 chequeos: posición exacta de los ecos (a la muestra), feedback (±0.05 dB),
  a tempo (1/4 = 500 ms, 1/8. = 375 ms), ping-pong (cada eco solo en su lado), desfase R, mono, feedback 0 y 100 %,
  mezcla de potencia constante y sin latencia, cortes grave/agudo contra la fórmula, ducking (−12.0 dB con voz y
  vuelve en el silencio), ancho 0 %, saturación, modulación, difusión (pico −12 dB con la misma energía), freeze,
  los 5 estilos, los 49 presets con la voz, Paralelo (seca exacta), reverso (el eco crece ~85 ms), tono +12 (1 kHz →
  2 kHz en el segundo eco), centro 0 % (−300 dB en mono), R a tempo (a la muestra) y renders repetibles (dos renders
  iguales: la modulación y el lo-fi arrancan siempre en la misma fase).
- `tests/ui_run.sh`: pruebas de la interfaz con el mouse en un REAPER propio (Tap, menús, controles nuevos, presets y
  flechas). `tests/perf.sh`: CPU. `tests/demo_presets.sh`: renders para escuchar presets.

## Detalles técnicos

- Dos líneas de hasta 4 s con lectura Hermite de 4 puntos. El tiempo se desliza (tape) mientras suena y salta directo
  con el transporte detenido o al dar play.
- Lazo por canal: pasa-altos y pasa-bajos SVF de 2º orden → filtro del estilo → (Lo-fi: 8 bits y muestreo / 3) →
  saturación (aprox. de tanh) → bloqueo de DC → 4 pasa-todo de difusión → línea.
- Mezcla de potencia constante (seca × cos, eco × sin), como Nube Verb; en Paralelo la seca queda en 1.
- Reverso: dos cabezas de lectura a media vuelta que recorren el tramo hacia atrás, con fundido sin².
- Tono en el lazo: desplazador de dos cabezas (ventana de 50 ms) solo en lo que vuelve por el feedback.

Nota sobre las pruebas: necesitan REAPER y Python con numpy, scipy y soundfile (`NUBE_PY=/ruta/a/python tests/run.sh`). Los casos con voz o música real usan grabaciones propias que no están en el repo (`tests/signals/`); sin ellas esos casos no se pueden correr.
