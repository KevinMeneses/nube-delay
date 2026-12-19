"""Genera nube_delay.jsfx desde src/nube_delay.template.jsfx y los presets de src/presets.py.
Marcadores: //@GEN:<NOMBRE>@ en una línea propia."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from presets import LIB, DEF
SRC, DST = ROOT / "src/nube_delay.template.jsfx", ROOT / "nube_delay.jsfx"

def num(x): return f"{x:g}"

def library():
    out = []
    for cat, items in LIB:
        for nm, prm in items:
            assert "," not in nm and "|" not in nm and nm not in [o[0] for o in out], nm
            for k in prm: assert k in DEF, (nm, k)
            out.append((nm, prm, cat))
    return out

def tree(lo, hi, leaf):
    if lo == hi: return leaf(lo)
    mid = (lo + hi) // 2
    return f"n <= {mid} ? {tree(lo, mid, leaf)} : {tree(mid + 1, hi, leaf)}"

def presets_code():
    lib = library(); n = len(lib)
    body = lambda k: "( " + " ".join(f"sset({i}, {num(v)});" for i, v in sorted(lib[k - 1][1].items())) + " )" if lib[k - 1][1] else "0"
    names = tree(1, n, lambda k: f'"{lib[k - 1][0]}"')
    defs = " ".join(f"sset({i}, {num(v)});" for i, v in sorted(DEF.items()))
    return (f"NPRESETS = {n};\nfunction preset_name(n)\n(\n  n < 1 || n > {n} ? \"\" : {names};\n);\n"
            f"function load_preset(n)\n(\n  {defs}\n  (n >= 1 && n <= {n}) ? ( {tree(1, n, body)}; );\n"
            f"  CUR_PRESET = n; upd = 1;\n);")

def menu_code():
    """Un submenú por categoría; gfx_showmenu cuenta el título (#) como 1 y no cuenta los submenús."""
    parts = ["#PRESETS DE NUBE DELAY"]
    for cat, items in LIB:
        names = [nm for nm, _ in items]
        if cat: parts += [">" + cat] + names[:-1] + ["<" + names[-1]]
        else: parts += names
    return ("function menu_presets() local(r)\n(\n"
            f'  #m = "{"|".join(parts)}";\n'
            "  gfx_x = dd_x; gfx_y = dd_y;\n  r = gfx_showmenu(#m);\n  r >= 2 ? load_preset(r - 1);\n);")

def slider21():
    pn = [nm for nm, *_ in library()]
    return f"slider21:0<0,{len(pn)},1{{-,{','.join(pn)}}}>-Cargar preset"

GEN = {"SLIDER21": slider21(), "PRESETS": presets_code(), "MENU": menu_code()}
txt = SRC.read_text()
# cada slider que usan los presets tiene que estar en sset() (en Verb 1.2 el 32 quedó afuera: los presets no lo fijaban)
_ss = txt[txt.index("function sset(i, v)"):]; _ss = _ss[:_ss.index("\n);")]
_cub = {int(n) for n in re.findall(r"i == (\d+) \?", _ss)}
_usa = set(DEF) | {k for _, it in LIB for _, prm in it for k in prm}
assert _usa <= _cub, f"sset() no cubre los sliders {sorted(_usa - _cub)}"
txt, k = re.subn(r"^[ \t]*//@GEN:(\w+)@[ \t]*$", lambda m: GEN[m.group(1)], txt, flags=re.M)
assert k == len(GEN), f"marcadores: {k} de {len(GEN)}"
first, rest = txt.split("\n", 1)
DST.write_text(first + "\n// ARCHIVO GENERADO por tools/build.py desde src/nube_delay.template.jsfx: editar la plantilla.\n" + rest)
print(f"ok: {DST.name} ({len(txt.splitlines())} líneas)")
