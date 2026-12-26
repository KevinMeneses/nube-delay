"""Presets de Nube Delay: una sola fuente. tools/build.py genera el menú (submenús por categoría), preset_name,
load_preset y la lista del slider 21. Cada preset fija todo lo de DEF y después lo suyo.
Uso (19) está en DEF, como en la 1.1: cargar un preset vuelve a Inserto salvo que el preset diga otra cosa."""
DIGITAL, CINTA, ANALOG, LOFI, DIFUSO = range(5)
ESTEREO, PINGPONG, MONO = range(3)
# figuras del slider 2 (0 = tiempo en ms)
N1_32, N1_16T, N1_16, N1_8T, N1_16D, N1_8, N1_4T, N1_8D, N1_4, N1_2T, N1_4D, N1_2, N1_2D, N1_1 = range(1, 15)
INSERTO, ENVIO, PARALELO = range(3)
TONO_OFF, OCT_UP, QUINTA_UP, CUARTA_UP, CUARTA_DN, QUINTA_DN, OCT_DN = range(7)
ALIAS = dict(ms=1, nota=2, desfase=3, fb=4, mix=5, ruteo=6, estilo=7, lc=8, hc=9, sat=10, mod=11, modhz=12, dif=13,
             width=14, duck=15, duckthr=16, duckrel=17, freeze=18, uso=19, out=20,
             rev=22, tono=23, tonocant=24, center=25, notar=26)
DEF = {1: 375, 2: 9, 3: 0, 4: 35, 5: 25, 6: 0, 7: 0, 8: 120, 9: 8000, 10: 0, 11: 0, 12: 0.6, 13: 0, 14: 100, 15: 0, 16: -30, 17: 250, 18: 0, 19: 0, 20: 0, 22: 0, 23: 0, 24: 50, 25: 100, 26: 0}

def P(name, **kw):
    return (name, {ALIAS[k]: v for k, v in kw.items()})

LIB = [
    ('Voz', [
        P('Voz - negra con ducking (cinta)', estilo=CINTA, fb=25, mix=18, lc=250, hc=6000, duck=8),
        P('Voz rap - 1/8 con puntillo ping-pong', ruteo=PINGPONG, nota=N1_8D, fb=30, mix=16, lc=300, hc=5000, duck=10),
        P('Voz trap - 1/4 ping-pong con ducking', ruteo=PINGPONG, mix=20, lc=250, hc=6000, duck=10),
        P('Voz drill - 1/8 tresillo', ruteo=PINGPONG, nota=N1_8T, fb=30, mix=15, lc=300, hc=5000, duck=8),
        P('Voz - retorno negra (envio)', estilo=CINTA, fb=30, mix=100, lc=300, hc=5000, uso=ENVIO, duck=6),
        P('Eco de final de frase (1/2 envio)', estilo=CINTA, nota=N1_2, fb=45, mix=100, lc=300, hc=4500, uso=ENVIO, duck=12),
        P('Throw de voz lejano (1/4. envio)', estilo=ANALOG, ruteo=PINGPONG, nota=N1_4D, fb=55, mix=100, lc=400, hc=3500, uso=ENVIO, sat=20),
        P('Slapback (rap 90s)', estilo=CINTA, ruteo=MONO, nota=0, ms=110, fb=0, mix=22, lc=150, hc=5000),
        P('Doblador corto (chorus de voz)', estilo=ANALOG, nota=0, ms=25, fb=0, lc=150, desfase=30, mod=40, modhz=0.8),
        # 1.2: solo lados, figuras distintas por lado, reverso y tono en el lazo. Paralelo: la voz queda entera
        P('Voz trap - 1/4 solo lados (voz limpia al centro)', nota=N1_4, desfase=8, fb=30, mix=24, lc=300, hc=6000,
          duck=8, center=0, width=140, uso=PARALELO),
        P('Voz - L 1/4 y R 1/8. (patron entre lados)', nota=N1_4, notar=N1_8D, fb=30, mix=22, lc=300, hc=5500, duck=8,
          center=50, width=150, uso=PARALELO),
        P('Voz drill - 1/8T ping-pong a los lados', ruteo=PINGPONG, nota=N1_8T, fb=38, mix=28, lc=350, hc=5000, duck=5,
          duckrel=120, center=40, uso=PARALELO),
        P('Doble solo lados (ancho y compatible mono)', nota=0, ms=18, desfase=40, fb=0, mix=40, lc=200, hc=9000,
          center=0, width=160, mod=20, modhz=0.5, estilo=ANALOG, uso=PARALELO),
        P('Voz reversa - 1/4 (chupa hacia la frase)', rev=1, nota=N1_4, fb=20, mix=28, lc=300, hc=6000, width=130, duck=6,
          uso=PARALELO),
        P('Reverso largo - throw de final (1/2 envio)', rev=1, nota=N1_2, fb=40, mix=100, lc=400, hc=4500, dif=30,
          width=150, uso=ENVIO),
        P('Eco que sube una octava (trap melodico)', ruteo=PINGPONG, nota=N1_4D, fb=45, mix=28, lc=400, hc=7000,
          duck=8, tono=OCT_UP, tonocant=60, uso=PARALELO),
        P('Eco que baja una octava (oscuro)', estilo=ANALOG, nota=N1_4, fb=45, mix=20, lc=150, hc=3500, sat=15, duck=8,
          tono=OCT_DN, tonocant=70, uso=PARALELO),
        P('Voz cielo - +12 difuso (envio)', estilo=DIFUSO, nota=N1_4D, fb=60, mix=100, lc=400, hc=8000, dif=60,
          width=160, mod=20, tono=OCT_UP, tonocant=80, uso=ENVIO),
    ]),
    ('Instrumentos', [
        P('Guitarra / pluck - 1/8. ancho', ruteo=PINGPONG, nota=N1_8D, fb=40, lc=200, hc=7000, width=150),
        P('Rhodes / keys - cinta suave', estilo=CINTA, fb=30, mix=18, lc=150, hc=5000, sat=15, mod=25, modhz=0.5),
        # 1.2
        P('Pluck / kalimba - 1/8 ping-pong que sube (+12)', ruteo=PINGPONG, nota=N1_8, fb=40, mix=26, lc=300, hc=9000,
          tono=OCT_UP, tonocant=50, uso=PARALELO),
        P('Keys - L 1/4. y R 1/4 (ancho ritmico)', estilo=CINTA, nota=N1_4D, notar=N1_4, fb=35, mix=19, lc=200,
          hc=6000, mod=15, modhz=0.5, width=150, uso=PARALELO),
        P('Guitarra - 1/8. solo lados', nota=N1_8D, desfase=6, fb=35, mix=20, lc=250, hc=7000, center=0, width=150,
          uso=PARALELO),
        P('Guitarra - reverso de ambiente (envio)', rev=1, nota=N1_4D, fb=45, mix=100, lc=300, hc=6000, dif=40,
          width=160, uso=ENVIO),
        P('Kalimba / campana - quintas que suben (envio)', estilo=DIFUSO, ruteo=PINGPONG, nota=N1_4, fb=55, mix=100,
          lc=400, hc=9000, dif=40, width=160, tono=QUINTA_UP, tonocant=50, uso=ENVIO),
    ]),
    ('Bateria', [
        P('Snare - eco 1/16 (trap)', nota=N1_16, fb=20, mix=15, lc=400),
        P('Hi-hat - 1/32 brillo', ruteo=PINGPONG, nota=N1_32, fb=40, mix=12, lc=1000, hc=12000),
        # 1.2
        P('Snare - 1/8T ping-pong (relleno)', ruteo=PINGPONG, nota=N1_8T, fb=30, mix=20, lc=500, hc=7000, uso=PARALELO),
        P('Snare - reverso de 1/4 (envio)', rev=1, nota=N1_4, fb=15, mix=100, lc=400, hc=7000, width=150, uso=ENVIO),
        P('Snare dub que baja (cinta envio)', estilo=CINTA, ruteo=PINGPONG, nota=N1_8D, fb=60, mix=100, lc=400,
          hc=3000, sat=30, mod=20, tono=QUINTA_DN, tonocant=40, uso=ENVIO),
        P('Clap - slap ancho solo lados', nota=0, ms=30, desfase=35, fb=10, mix=26, lc=300, hc=10000, center=0,
          width=170, uso=PARALELO),
        P('Hi-hats - L 1/16 y R 1/8T (rebote)', nota=N1_16, notar=N1_8T, fb=25, mix=16, lc=2000, hc=14000,
          width=150, uso=PARALELO),
    ]),
    ('Caracter y efectos', [
        P('Dub / dancehall (feedback alto)', estilo=CINTA, ruteo=PINGPONG, nota=N1_8D, fb=70, mix=30, lc=300, hc=2500, sat=40, mod=20),
        P('Cinta vieja', estilo=CINTA, nota=N1_8, fb=45, hc=4500, sat=30, mod=50, modhz=0.4),
        P('Analogico oscuro (BBD)', estilo=ANALOG, fb=50, lc=100, hc=3000, mod=30),
        P('Lo-fi / telefono', estilo=LOFI, nota=N1_8, lc=20, hc=20000),
        P('Radio en la pared (lo-fi 1/4)', estilo=LOFI, fb=40, mix=30, lc=500, hc=3000, sat=40),
        P('Doble ancho (Haas)', nota=0, ms=12, fb=0, mix=30, lc=20, hc=20000, desfase=50, width=200),
        P('Ambient difuso (pads)', estilo=DIFUSO, nota=N1_4D, fb=65, mix=35, lc=150, hc=6000, mod=30, width=150),
        P('Pad - nube difusa (envio)', estilo=DIFUSO, nota=N1_4D, fb=75, mix=100, lc=200, hc=5000, uso=ENVIO, dif=80, mod=30, width=180),
        P('Textura casi infinita (envio)', estilo=DIFUSO, fb=90, mix=100, lc=150, hc=5000, uso=ENVIO, dif=60, mod=20, out=-4),
        # 1.2: reverso y tono en el lazo
        P('Dub de dos tiempos (L 1/4. y R 1/8)', estilo=CINTA, nota=N1_4D, notar=N1_8, fb=62, mix=28, lc=300, hc=2500,
          sat=35, mod=20, uso=PARALELO),
        P('Reverso psicodelico (cinta)', estilo=CINTA, rev=1, nota=N1_4, fb=50, mix=28, lc=200, hc=5000, sat=20,
          mod=40, modhz=0.4, width=150, uso=PARALELO),
        P('Espiral de quintas (envio)', estilo=DIFUSO, ruteo=PINGPONG, nota=N1_4, fb=70, mix=100, lc=300, hc=8000,
          dif=40, width=170, tono=QUINTA_UP, tonocant=100, uso=ENVIO),
        P('Escalera que baja (octavas abajo envio)', estilo=ANALOG, nota=N1_4D, fb=72, mix=100, lc=80, hc=4000,
          sat=15, tono=OCT_DN, tonocant=100, uso=ENVIO),
        P('Shimmer de octava (pads envio)', estilo=DIFUSO, nota=N1_4D, fb=70, mix=100, lc=300, hc=9000, dif=70,
          mod=25, width=180, tono=OCT_UP, tonocant=70, uso=ENVIO, out=-2),
        P('Textura reversa casi infinita (envio)', estilo=DIFUSO, rev=1, nota=N1_2, fb=86, mix=100, lc=200, hc=5000,
          dif=60, mod=20, width=170, uso=ENVIO, out=-4),
        P('Lo-fi al reves (cassette envio)', estilo=LOFI, rev=1, nota=N1_2, fb=35, mix=100, lc=400, hc=3500, sat=30,
          uso=ENVIO),
    ]),
    (None, [
        P('Por defecto'),
    ]),
]
