"""Formato T: "mini historia animada en 2ª persona" (2-dic-2026).
Estructura inspirada en los virales «You are Jensen Huang…»: frases muy cortas en 2ª persona, un plano nuevo cada 0,8–1,5 s,
cámara siempre en movimiento, subtítulos palabra a palabra y efecto de sonido en cada corte.
Personajes propios: cabeza redonda blanca con volumen, ojos grandes, cuerpo pequeño y extremidades de palo; casco con el oficio
escrito; la recepcionista con IA es fija y naranja.

Uso: python3 generador/segunda_persona.py historias/<id>.json videos/<id>.mp4
Necesita: HyperFrames (skill en .claude/skills/hyperframes), Chrome, Kokoro (generador/tts.py), faster-whisper, ffmpeg.
Deja también <salida>_revision.jpg (un fotograma por plano)."""
import html as _h, json, os, re, shutil, subprocess, sys
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "generador"))
from tts import hablar, guardar, pronunciar, revisar_acentos, SR  # noqa: E402
import re as _re

H = json.load(open(sys.argv[1]))
OUT = os.path.abspath(sys.argv[2])
WORK = f"/tmp/2p_{H['id']}"
P = f"{WORK}/p"
INK = "#1d1b19"; NAR = "#e8692e"; NAR2 = "#ff8a3d"
CLI = os.path.join(REPO, ".claude/skills/hyperframes/scripts/plugin-cli.mjs")
ENV = dict(os.environ, DO_NOT_TRACK="1", HYPERFRAMES_TELEMETRY="0", PUPPETEER_EXECUTABLE_PATH="/usr/bin/google-chrome")
PRO = H["protagonista"]; COMP = H.get("competencia", {"nombre": "Pepe", "oficio": "COMPETENCIA", "color": "#7a4fb0", "casco": "#e5e0d6"})

def limpio(t): return t.replace("*", "")
esc = _h.escape

# ---------------------------------------------------------------- 1. voz por plano + tiempos por palabra
os.makedirs(WORK, exist_ok=True)
V = H.get("voz", {}); VID = V.get("id", "em_santa"); VEL = V.get("velocidad", 1.0)
PAUSA = V.get("pausa", 0.34)        # silencio tras cada frase (Hugo 2-dic: «que pare más entre frases»)
PAUSA_FRASE = V.get("pausa_interna", 0.3)   # entre oraciones dentro de un mismo plano («Sábado. Las diez…»)
PRE_GOLPE = 0.22                    # silencio extra antes de los golpes (impacto / giro / remate)
MIN = 0.85
avisos = []; MOTORES = set()
def tono(a, f):
    """Sube/baja el tono un poco (y la velocidad lo mismo) para que no suene monótono."""
    if abs(f - 1) < 1e-3: return a
    return np.interp(np.arange(0, len(a), f), np.arange(len(a)), a).astype(np.float32)
def frase_audio(i, pl):
    txt = pronunciar(limpio(pl["voz"]), H.get("pronunciacion"))
    avisos.extend(f"plano {i+1}: {x}" for x in revisar_acentos(txt))
    base = pl.get("vel", VEL * (0.93 if pl.get("impacto") else 1.0))
    trozos_ = [x for x in _re.split(r"(?<=[.!?…])\s+", txt) if x.strip()]
    partes = []
    for k, o in enumerate(trozos_):
        exc = "!" in o or "¡" in o; preg = "?" in o
        v = base * (0.94 if (exc or preg) else 1.0)
        f = 1.04 if preg else 1.035 if exc else (0.975 if pl.get("impacto") else (1.012 if (i + k) % 2 else 0.988))
        crudo = hablar(o, VID, v)
        import tts as _tts
        partes.append(crudo if _tts.ULTIMO_MOTOR == "elevenlabs" else tono(crudo, f))   # ElevenLabs ya entona solo
        MOTORES.add(_tts.ULTIMO_MOTOR)
        if k < len(trozos_) - 1: partes.append(np.zeros(int(PAUSA_FRASE * SR), np.float32))
    return np.concatenate(partes)
planos = H["planos"]; t = 0.0; trozos = []
for i, pl in enumerate(planos):
    a = frase_audio(i, pl)
    d = len(a) / SR
    pre = PRE_GOLPE if (pl.get("impacto") or pl.get("camara") == "golpe") and i else 0.05
    post = PAUSA + (0.15 if pl["voz"].rstrip().endswith("…") else 0)
    dur = max(MIN, pre + d + post) + (1.0 if pl["escena"] == "cta" else 0)
    v0 = t + pre
    trozos.append({"i": i, "t0": round(t, 3), "t1": round(t + dur, 3), "v0": round(v0, 3), "v1": round(v0 + d, 3), "crudo": a})
    t += dur
T = round(t, 3)
voz = np.zeros(int(T * SR) + SR, np.float32)
for tr in trozos:
    s = int(tr["v0"] * SR); voz[s:s + len(tr["crudo"])] += tr["crudo"]
guardar(voz[:int(T * SR)], f"{WORK}/voz.wav")

from faster_whisper import WhisperModel  # noqa: E402
wm = WhisperModel("small", compute_type="int8")
WORDS = []
for tr, pl in zip(trozos, planos):
    o = tr["crudo"] / 32768.0
    o16 = np.interp(np.arange(0, len(o), SR / 16000), np.arange(len(o)), o).astype(np.float32)
    segs, _ = wm.transcribe(o16, language="es", word_timestamps=True)
    ws = [w for s in segs for w in s.words]
    guion = pl["voz"].replace("…", "… ").split()
    if ws and len(ws) == len(guion):
        tiempos = [(w.start, w.end) for w in ws]
    else:
        a0, a1 = (ws[0].start, ws[-1].end) if ws else (0, len(o) / SR)
        L = sum(len(g) + 1 for g in guion); acc = 0; tiempos = []
        for g in guion:
            ini = a0 + (a1 - a0) * acc / L; acc += len(g) + 1; tiempos.append((ini, a0 + (a1 - a0) * acc / L - 0.03))
    clave = False
    for k, g in enumerate(guion):
        ab = g.startswith("*"); ce = g.rstrip(".,:;…!?").endswith("*")
        if ab: clave = True
        WORDS.append({"p": tr["i"], "w": g.replace("*", ""), "clave": clave, "t0": round(tr["v0"] + tiempos[k][0], 3), "t1": round(tr["v0"] + tiempos[k][1], 3)})
        if ce: clave = False
def t_clave(i):
    ws = [w for w in WORDS if w["p"] == i and w["clave"]]
    return ws[0]["t0"] if ws else trozos[i]["v0"] + 0.1

# ---------------------------------------------------------------- 2. dibujos
def ojos(g):
    def par(fn): return fn(-48) + fn(48)
    blanco = lambda x, rx=36, ry=44: f'<ellipse cx="{x}" cy="-10" rx="{rx}" ry="{ry}" fill="#fff" stroke="{INK}" stroke-width="7"/>'
    if g in ("dormido", "feliz_dormido"):
        return par(lambda x: f'<path d="M{x-26} -6 Q{x} 14 {x+26} -6" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    if g in ("brazos_arriba", "feliz"):
        return par(lambda x: f'<path d="M{x-26} 4 Q{x} -28 {x+26} 4" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    if g == "estrellas":
        star = lambda x: blanco(x) + f'<path transform="translate({x} -10) scale(1.25)" d="M0 -26 L7 -8 L26 -8 L11 4 L17 23 L0 12 L-17 23 L-11 4 L-26 -8 L-7 -8 Z" fill="#ffc21a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        return par(star)
    if g == "sorpresa":
        return par(lambda x: blanco(x, 40, 50) + f'<circle cx="{x}" cy="-8" r="10" fill="{INK}"/>')
    if g == "sudor":
        return par(lambda x: blanco(x) + f'<circle cx="{x + (6 if x < 0 else -6)}" cy="0" r="12" fill="{INK}"/>') + \
            f'<path d="M-82 -66 L-20 -52 M82 -66 L20 -52" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
    if g == "orgullo":
        return par(lambda x: blanco(x) + f'<path d="M{x-37} -14 Q{x} -40 {x+37} -14 L{x+37} -54 L{x-37} -54 Z" fill="#f3f3f6" stroke="{INK}" stroke-width="6"/><circle cx="{x}" cy="-2" r="14" fill="{INK}"/>')
    return par(lambda x: blanco(x) + f'<circle cx="{x}" cy="-4" r="17" fill="{INK}"/><circle cx="{x+6}" cy="-11" r="6" fill="#fff"/>')

def boca(g):
    return {"sorpresa": f'<ellipse cx="0" cy="62" rx="18" ry="24" fill="{INK}"/>',
            "sudor": f'<path d="M-30 66 Q-15 54 0 66 Q15 78 30 66" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>',
            "dormido": f'<ellipse cx="0" cy="62" rx="10" ry="8" fill="{INK}"/>',
            "brazos_arriba": f'<path d="M-44 46 Q0 110 44 46 Z" fill="{INK}"/><path d="M-22 70 Q0 86 22 70" fill="#e8584e"/>',
            "estrellas": f'<path d="M-44 46 Q0 104 44 46 Z" fill="{INK}"/>',
           }.get(g, f'<path d="M-34 52 Q0 82 34 52" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')

def cabeza(g, grad="gcab", casco=None, auriculares=False):
    s = f'<circle cx="0" cy="0" r="120" fill="url(#{grad})" stroke="{INK}" stroke-width="8"/>'
    s += f'<ellipse cx="-62" cy="40" rx="18" ry="11" fill="#ffb3a7" opacity="0.6"/><ellipse cx="62" cy="40" rx="18" ry="11" fill="#ffb3a7" opacity="0.6"/>'
    s += ojos(g) + boca(g)
    if g == "sudor":
        s += f'<path d="M108 -40 Q122 -14 108 -4 Q94 -14 108 -40 Z" fill="#7cc7ff" stroke="{INK}" stroke-width="4"/><path d="M-112 -20 Q-100 4 -112 12 Q-124 4 -112 -20 Z" fill="#7cc7ff" stroke="{INK}" stroke-width="4"/>'
    if casco:
        s += f'<path d="M-118 -38 Q-118 -142 0 -142 Q118 -142 118 -38 Z" fill="{casco}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>' \
             f'<path d="M-140 -38 L140 -38" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M-140 -38 L140 -38" stroke="{casco}" stroke-width="8" stroke-linecap="round"/>' \
             f'<path d="M0 -142 L0 -44" stroke="{INK}" stroke-width="5" opacity="0.35"/>'
    if auriculares:
        s += f'<path d="M-122 -10 Q-122 -150 0 -150 Q122 -150 122 -10" fill="none" stroke="{INK}" stroke-width="12"/>' \
             f'<rect x="-142" y="-36" width="34" height="62" rx="14" fill="{INK}"/><rect x="108" y="-36" width="34" height="62" rx="14" fill="{INK}"/>' \
             f'<path d="M-124 20 Q-110 86 -40 82" fill="none" stroke="{INK}" stroke-width="7"/><circle cx="-36" cy="82" r="11" fill="{INK}"/>'
    return s

def personaje(g="normal", color="#3a6fb0", casco="#f2c230", oficio="", rec=False, id_=""):
    brazos = (f'<path d="M-72 150 L-150 40 M72 150 L150 40" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
              f'<circle cx="-152" cy="34" r="16" fill="#fff" stroke="{INK}" stroke-width="6"/><circle cx="152" cy="34" r="16" fill="#fff" stroke="{INK}" stroke-width="6"/>') \
        if g == "brazos_arriba" else \
        (f'<path d="M-72 150 L-128 250 M72 150 L128 250" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
         f'<circle cx="-130" cy="256" r="16" fill="#fff" stroke="{INK}" stroke-width="6"/><circle cx="130" cy="256" r="16" fill="#fff" stroke="{INK}" stroke-width="6"/>')
    fs = max(18, min(34, int(330 / max(1, len(oficio)) * 1.25))) if oficio else 30
    cuerpo = (f'<ellipse cx="0" cy="372" rx="120" ry="18" fill="#000" opacity="0.18"/>'
              f'<path d="M-36 300 L-44 362 M36 300 L44 362" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
              f'<ellipse cx="-52" cy="364" rx="28" ry="12" fill="{INK}"/><ellipse cx="52" cy="364" rx="28" ry="12" fill="{INK}"/>'
              + brazos +
              f'<rect x="-84" y="112" width="168" height="196" rx="46" fill="{color}" stroke="{INK}" stroke-width="8"/>'
              f'<rect x="-84" y="112" width="168" height="196" rx="46" fill="url(#gvol)"/>'
              + (f'<text x="0" y="{222 + fs//3}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="{fs}" fill="#fff" stroke="{INK}" stroke-width="5" paint-order="stroke">{esc(oficio)}</text>' if oficio else ""))
    cab = cabeza(g, "grec" if rec else "gcab", None if rec else casco, auriculares=rec)
    return f'<g filter="url(#sombra)">{cuerpo}<g id="{id_}cab">{cab}</g></g>'

def fondo(f):
    if f == "marca":
        return (f'<rect width="1080" height="1920" fill="#fff7ef"/><circle cx="540" cy="700" r="560" fill="#ffe3cc"/>'
                f'<circle cx="540" cy="700" r="380" fill="#ffd2ad"/>'
                + "".join(f'<path d="M540 700 L{540 + 1400*np.cos(a):.0f} {700 + 1400*np.sin(a):.0f}" stroke="#ffc69a" stroke-width="46" opacity="0.35"/>' for a in np.linspace(0, 2*np.pi, 14, endpoint=False)))
    top, bot = ("#4a2f7c", "#7c5cb8") if f == "lila" else ("#141f4a", "#2f3f86")
    estrellas = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="0.7"/>' for x, y, r in ((120, 260, 4), (930, 330, 5), (820, 180, 3), (210, 520, 3), (980, 760, 4), (70, 900, 3), (640, 230, 3)))
    luna = '<circle cx="880" cy="300" r="58" fill="#ffe9a8"/><circle cx="906" cy="282" r="54" fill="' + top + '"/>' if f == "noche" else ""
    return f'<rect width="1080" height="1920" fill="url(#g{f})"/>{estrellas}{luna}'

def movil(pl, i):
    msgs = ""; y = 360
    for k, (quien, txt) in enumerate(pl["chat"]):
        ultimo = k == len(pl["chat"]) - 1
        lado = "der" if quien == "rec" else "izq"
        msgs += f'<div class="msg {lado}" id="m{i}_{k}"' + (' data-nuevo="1"' if ultimo else "") + f'>{esc(txt)}</div>'
    botones = "".join(f'<div class="boton" id="b{i}_{k}">{esc(b)}</div>' for k, b in enumerate(pl.get("botones", [])))
    return (f'<div class="movil"><div class="mhead"><div class="mav">{esc(pl.get("titulo", "Cliente")[0])}</div>'
            f'<div class="mtit">{esc(pl.get("titulo", "Cliente"))}<small>WhatsApp · {esc(pl.get("hora", "22:40"))}</small></div></div>'
            f'<div class="mchat">{msgs}<div class="botones">{botones}</div></div></div>')

def escena(pl, i):
    e = pl["escena"]; g = pl.get("gesto", "normal")
    svg = lambda inner: f'<svg data-layout-allow-overflow class="lienzo" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>{fondo(pl.get("fondo","noche"))}<g id="cam{i}">{inner}</g></svg>'
    extra = ""
    if e == "personaje":
        esc_ = 1.2 if pl.get("plano") == "medio" else 1.45
        inner = f'<g transform="translate(540 {560 if esc_ > 1.3 else 600}) scale({esc_})"><g id="pj{i}">{personaje(g, PRO["color"], PRO["casco"], PRO["oficio"], id_=f"p{i}")}</g></g>'
        if pl.get("cartel"):
            extra = f'<div class="cartel" id="cart{i}">{esc(pl["cartel"])}</div>'
        return svg(inner) + extra
    if e == "reloj":
        inner = (f'<g transform="translate(540 700)"><g id="rel{i}"><rect x="-400" y="-230" width="800" height="430" rx="70" fill="#0b1230" stroke="{INK}" stroke-width="12" filter="url(#sombra)"/>'
                 f'<rect x="-360" y="-190" width="720" height="350" rx="44" fill="#13204f"/>'
                 f'<text x="0" y="-110" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="64" fill="#9fb4ff">{esc(pl.get("dia",""))}</text>'
                 f'<text id="hr{i}" x="0" y="120" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="230" fill="#ff5a4e">{esc(pl["hora"])}</text></g></g>')
        return svg(inner)
    if e == "movil":
        return svg("") + movil(pl, i)
    if e in ("cama", "aviso"):
        inner = (f'<g transform="translate(540 760)"><g id="cama{i}">'
                 f'<rect x="-420" y="-260" width="70" height="420" rx="30" fill="#8a5d3d" stroke="{INK}" stroke-width="8"/>'
                 f'<rect x="-380" y="40" width="760" height="120" rx="30" fill="#8a5d3d" stroke="{INK}" stroke-width="8"/>'
                 f'<ellipse cx="-230" cy="0" rx="120" ry="60" fill="#fff" stroke="{INK}" stroke-width="8"/>'
                 f'<g transform="translate(-200 -70) rotate(-12) scale(0.9)"><g id="cabd{i}">{cabeza(g, casco=None)}</g></g>'
                 f'<path d="M-330 30 Q-120 -40 380 0 L380 90 L-340 90 Z" fill="{PRO["color"]}" stroke="{INK}" stroke-width="8"/>'
                 f'<path d="M-330 30 Q-120 -40 380 0 L380 90 L-340 90 Z" fill="url(#gvol)"/>'
                 f'<g transform="translate(300 -200)"><rect x="-70" y="40" width="160" height="150" rx="16" fill="#a8774f" stroke="{INK}" stroke-width="8"/>'
                 f'<g id="tel{i}"><rect x="-30" y="-40" width="74" height="120" rx="14" fill="{INK}"/><rect x="-22" y="-30" width="58" height="96" rx="8" fill="#7ef0a4"/></g></g>'
                 f'</g></g>'
                 f'<text id="zz{i}" x="430" y="520" font-family="Fredoka" font-weight="700" font-size="90" fill="#fff" stroke="{INK}" stroke-width="6" paint-order="stroke">Z z z</text>')
        if e == "aviso":
            extra = f'<div class="aviso" id="av{i}"><b>norte.local · Recepcionista IA</b>{esc(pl["aviso"])}</div>'
        return svg(inner) + extra
    if e == "competencia":
        inner = (f'<g transform="translate(540 600) scale(1.35)"><g id="pj{i}">{personaje(g, COMP["color"], COMP["casco"], COMP["oficio"], id_=f"p{i}")}'
                 f'<g transform="translate(118 -10) rotate(14)"><rect x="-26" y="-60" width="52" height="110" rx="12" fill="{INK}"/></g></g></g>')
        if pl.get("bocadillo"):
            extra = f'<div class="bocadillo" id="boc{i}">{esc(pl["bocadillo"])}</div>'
        return svg(inner) + extra
    if e == "contador":
        inner = (f'<g transform="translate(260 760) scale(0.9)"><g id="pj{i}">{personaje("sudor", PRO["color"], PRO["casco"], PRO["oficio"], id_=f"p{i}")}</g></g>'
                 f'<g transform="translate(650 560)"><g id="cnt{i}"><rect x="-230" y="-260" width="460" height="500" rx="50" fill="#fff" stroke="{INK}" stroke-width="10" filter="url(#sombra)"/>'
                 f'<text id="num{i}" x="0" y="70" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="290" fill="#e23b3b">{pl["de"]}</text>'
                 f'<text x="0" y="170" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="44" fill="{INK}">{esc(pl["texto"])}</text></g></g>')
        return svg(inner)
    if e == "recepcionista":
        brillos = "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 Q6 -6 40 0 Q6 6 0 40 Q-6 6 -40 0 Q-6 -6 0 -40 Z" fill="#ffc21a" stroke="{INK}" stroke-width="5" class="brillo"/>'
                          for x, y, s in ((220, 380, 1.1), (860, 420, 0.9), (180, 900, 0.8), (900, 950, 1.2), (540, 250, 0.7)))
        inner = f'{brillos}<g transform="translate(540 600) scale(1.4)"><g id="pj{i}">{personaje("feliz", NAR, None, "RECEPCIONISTA IA", rec=True, id_=f"p{i}")}</g></g>'
        return svg(inner)
    if e == "calendario":
        inner = (f'<g transform="translate(540 680) rotate(-3)"><g id="cal{i}"><rect x="-360" y="-380" width="720" height="760" rx="50" fill="#fff" stroke="{INK}" stroke-width="10" filter="url(#sombra)"/>'
                 f'<path d="M-360 -330 Q-360 -380 -310 -380 L310 -380 Q360 -380 360 -330 L360 -200 L-360 -200 Z" fill="#e23b3b" stroke="{INK}" stroke-width="10"/>'
                 f'<text x="0" y="-262" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="92" fill="#fff">{esc(pl["dia"])}</text>'
                 f'<text x="0" y="-20" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="200" fill="{INK}">{esc(pl["hora"])}</text>'
                 f'<rect x="-300" y="60" width="600" height="130" rx="26" fill="#ffe3cc" stroke="{NAR}" stroke-width="6"/>'
                 f'<text x="0" y="142" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="50" fill="{INK}">{esc(pl["visita"])}</text></g></g>')
        extra = f'<div class="sello" id="sel{i}">VISITA CREADA ✓</div>'
        return svg(inner) + extra
    if e == "cta":
        inner = f'<g transform="translate(540 760) scale(0.95)"><g id="pj{i}">{personaje("brazos_arriba", NAR, None, "RECEPCIONISTA IA", rec=True, id_=f"p{i}")}</g></g>'
        extra = (f'<div class="marca" id="mk{i}"><img src="assets/logo.svg" alt=""/>norte.local</div>'
                 f'<div class="ctab" id="ctab{i}">Comenta <b>RECEPCIÓN</b></div>')
        return svg(inner) + extra
    raise ValueError(e)

DEFS = (f'<radialGradient id="gcab" cx="0.38" cy="0.32" r="0.75"><stop offset="0" stop-color="#ffffff"/><stop offset="0.7" stop-color="#f1f1f5"/><stop offset="1" stop-color="#d9d9e3"/></radialGradient>'
        f'<radialGradient id="grec" cx="0.38" cy="0.32" r="0.75"><stop offset="0" stop-color="#ffb071"/><stop offset="0.7" stop-color="{NAR2}"/><stop offset="1" stop-color="{NAR}"/></radialGradient>'
        f'<linearGradient id="gvol" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0.18"/><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.22"/></linearGradient>'
        f'<linearGradient id="gnoche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141f4a"/><stop offset="1" stop-color="#2f3f86"/></linearGradient>'
        f'<linearGradient id="glila" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2f7c"/><stop offset="1" stop-color="#7c5cb8"/></linearGradient>'
        f'<filter id="sombra" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#000" flood-opacity="0.28"/></filter>')

# ---------------------------------------------------------------- 3. composición + animación
clips, JS, sfx = [], [], []
J = JS.append
def fx(nombre, t_, vol=0.5, dur=1.0):
    sfx.append(f'<audio id="fx{len(sfx)}" class="clip" src="assets/{nombre}" data-start="{max(0, t_):.3f}" data-duration="{dur}" data-volume="{vol}" data-track-index="{20 + len(sfx)}"></audio>')
SFX = {"ding": ("notification.mp3", 0.6), "caja": ("caja.wav", 0.55), "ring": ("ring.wav", 0.35), "error": ("error.mp3", 0.5),
       "sparkle": ("sparkle.mp3", 0.55), "pop": ("pop.mp3", 0.55)}
for tr, pl in zip(trozos, planos):
    i, a, b = tr["i"], tr["t0"], tr["t1"]; d = b - a; e = pl["escena"]; tk = t_clave(i)
    clips.append(f'<div id="pl{i}" class="plano clip" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="{i % 2}">{escena(pl, i)}</div>')
    # entrada: barrido rápido con desenfoque de movimiento (salvo el primero)
    if i:
        J(f'tl.fromTo("#pl{i}", {{ x: 260, filter: "blur(22px)" }}, {{ x: 0, filter: "blur(0px)", duration: 0.17, ease: "power3.out" }}, {a:.3f});')
        fx("whoosh-short.mp3", a - 0.06, 0.32, 0.5)
    cam = f"#cam{i}" if e != "movil" else f"#pl{i} .movil"
    origen = "50% 32%" if e in ("personaje", "competencia", "recepcionista") else ("50% 100%" if e == "movil" else "50% 45%")
    if pl.get("camara") == "golpe":   # zoom de golpe a la cara en la palabra clave y deriva lenta
        J(f'tl.fromTo("{cam}", {{ scale: 1 }}, {{ scale: 1.06, transformOrigin: "{origen}", duration: {max(0.1, tk - a):.2f}, ease: "none" }}, {a:.3f});')
        J(f'tl.to("{cam}", {{ scale: 1.32, transformOrigin: "{origen}", duration: 0.16, ease: "back.out(2)" }}, {tk - 0.04:.3f});')
        J(f'tl.to("{cam}", {{ scale: 1.38, duration: {max(0.2, b - tk - 0.12):.2f}, ease: "none" }}, {tk + 0.12:.3f});')
    else:                             # zoom in lento
        J(f'tl.fromTo("{cam}", {{ scale: 1 }}, {{ scale: 1.09, transformOrigin: "{origen}", duration: {d:.2f}, ease: "none" }}, {a:.3f});')
        if d > 1.55:                  # plano largo: corte de encuadre a mitad (jump cut) para no pasar de ~1,5 s por encuadre
            mid = a + d / 2
            z = 1.12 if e == "movil" else 1.24
            J(f'tl.set("{cam}", {{ scale: {z}, x: {(-1) ** i * 40}, transformOrigin: "{origen}" }}, {mid:.3f});')
            J(f'tl.to("{cam}", {{ scale: {z + 0.05}, duration: {b - mid:.2f}, ease: "none" }}, {mid + 0.01:.3f});')
            fx("whoosh-short.mp3", mid - 0.05, 0.22, 0.4)
    if pl.get("impacto"):
        J(f'tl.fromTo("#pl{i}", {{ y: 0 }}, {{ y: 14, duration: 0.04, yoyo: true, repeat: 7, ease: "none" }}, {tk:.3f});')
        fx("impact-bass-1.mp3", tk - 0.02, 0.55, 1.0)
    if pl.get("sfx") in SFX:
        n, v = SFX[pl["sfx"]]; fx(n, tk - 0.05 if pl["sfx"] in ("caja", "error") else a + 0.08, v, 1.2)
    # vida de los personajes
    if e in ("personaje", "competencia", "recepcionista", "cta", "contador"):
        J(f'tl.fromTo("#p{i}cab", {{ rotation: -4 }}, {{ rotation: 4, transformOrigin: "0px 100px", duration: 0.35, yoyo: true, repeat: {max(1, int(d / 0.35))}, ease: "sine.inOut" }}, {a:.3f});')
        J(f'tl.fromTo("#pj{i}", {{ y: 30, scaleY: 0.92 }}, {{ y: 0, scaleY: 1, transformOrigin: "50% 100%", duration: 0.25, ease: "back.out(3)" }}, {a:.3f});')
    if e == "personaje" and pl.get("cartel"):
        J(f'tl.fromTo("#cart{i}", {{ scale: 0, rotation: -18 }}, {{ scale: 1, rotation: -6, duration: 0.3, ease: "back.out(3)" }}, {tk:.3f});')
    if e == "reloj":
        J(f'tl.to("#hr{i}", {{ opacity: 0.6, duration: 0.12, yoyo: true, repeat: {max(1, int(d / 0.24))} }}, {a + 0.3:.3f});')
    if e == "movil":
        J(f'tl.fromTo("#pl{i} .msg[data-nuevo]", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2.4)" }}, {a + 0.12:.3f});')
        for k in range(len(pl.get("botones", []))):
            J(f'tl.fromTo("#b{i}_{k}", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {tk + 0.12 * k:.3f});')
    if e in ("cama", "aviso"):
        J(f'tl.fromTo("#zz{i}", {{ y: 0, opacity: 0.3 }}, {{ y: -60, opacity: 1, duration: {d:.2f}, ease: "none" }}, {a:.3f});')
        J(f'tl.fromTo("#tel{i}", {{ rotation: -8 }}, {{ rotation: 8, transformOrigin: "7px 20px", duration: 0.06, yoyo: true, repeat: {max(3, int(d / 0.12))}, ease: "none" }}, {a:.3f});')
        if e == "aviso":
            J(f'tl.fromTo("#av{i}", {{ y: -320 }}, {{ y: 0, duration: 0.3, ease: "back.out(1.8)" }}, {a + 0.1:.3f});')
    if e == "competencia" and pl.get("bocadillo"):
        J(f'tl.fromTo("#boc{i}", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, transformOrigin: "20% 100%", duration: 0.25, ease: "back.out(2.6)" }}, {tk:.3f});')
    if e == "contador":
        valores = pl.get("pasos", [1, 5, pl["a"]])
        for k, w in enumerate([w for w in WORDS if w["p"] == i][:3]):
            J(f'tl.call(() => {{ document.querySelector("#num{i}").textContent = "{valores[min(k, len(valores) - 1)]}"; }}, null, {w["t0"]:.3f});')
            J(f'tl.fromTo("#cnt{i}", {{ scale: 1.25 }}, {{ scale: 1, transformOrigin: "650px 560px", duration: 0.2, ease: "back.out(3)" }}, {w["t0"]:.3f});')
            fx("pop.mp3", w["t0"], 0.4, 0.4)
    if e == "recepcionista":
        J(f'tl.fromTo("#pl{i} .brillo", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, transformOrigin: "50% 50%", duration: 0.3, stagger: 0.06, ease: "back.out(3)" }}, {a + 0.05:.3f});')
        J(f'tl.fromTo("#pj{i}", {{ y: 900 }}, {{ y: 0, duration: 0.35, ease: "back.out(1.5)" }}, {a:.3f});')
    if e == "calendario":
        J(f'tl.fromTo("#sel{i}", {{ scale: 2.4, opacity: 0, rotation: -25 }}, {{ scale: 1, opacity: 1, rotation: -12, duration: 0.22, ease: "power4.in" }}, {tk - 0.1:.3f});')
    if e == "cta":
        J(f'tl.fromTo("#mk{i}", {{ y: -80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {a + 0.1:.3f});')
        J(f'tl.fromTo("#ctab{i}", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }}, {tk:.3f});')
        J(f'tl.to("#ctab{i}", {{ scale: 1.06, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {tk + 0.4:.3f});')

# subtítulos: 1-3 palabras, palabra clave en naranja
caps, cj = [], []
grupos, cur = [], []
for k, w in enumerate(WORDS):
    cur.append(w)
    sig = WORDS[k + 1] if k + 1 < len(WORDS) else None
    largo = len(" ".join(x["w"] for x in cur))
    if (sig is None or sig["p"] != w["p"] or len(cur) == 3 or largo + len(sig["w"]) + 1 > 13
            or (w["w"][-1] in ".,:;?!…" and (len(cur) > 1 or len(w["w"]) > 4))):
        grupos.append(cur); cur = []
for k, gr in enumerate(grupos):
    t0 = gr[0]["t0"] - 0.04
    fin = grupos[k + 1][0]["t0"] - 0.04 if k + 1 < len(grupos) and grupos[k + 1][0]["p"] == gr[0]["p"] else min(trozos[gr[0]["p"]]["t1"], gr[-1]["t1"] + 0.3)
    txt = " ".join(f'<span id="c{k}_{j}" class="{"k" if w["clave"] else ""}">{esc(w["w"].rstrip(",.:;…!").lstrip("¡¿…"))}</span>' for j, w in enumerate(gr))
    caps.append(f'<div id="cap{k}" class="cap clip" data-start="{t0:.3f}" data-duration="{max(0.12, fin - t0):.3f}" data-track-index="9"><div>{txt}</div></div>')
    cj.append(f'tl.fromTo("#cap{k} div", {{ scale: 0.7, y: 24, rotation: -3 }}, {{ scale: 1, y: 0, rotation: 0, duration: 0.18, ease: "back.out(2.6)" }}, {t0:.3f});')
    for j, w in enumerate(gr):   # palabra que suena: caja naranja que salta; la anterior vuelve a su color
        cj.append(f'tl.to("#c{k}_{j}", {{ backgroundColor: "{NAR}", color: "#ffffff", scale: 1.12, rotation: {(-2, 2)[j % 2]}, duration: 0.08, ease: "back.out(3)" }}, {w["t0"] - 0.02:.3f});')
        if j: cj.append(f'tl.to("#c{k}_{j-1}", {{ backgroundColor: "rgba(0,0,0,0)", color: "{"#ffd23f" if gr[j-1]["clave"] else "#ffffff"}", scale: 1, rotation: 0, duration: 0.08 }}, {w["t0"] - 0.02:.3f});')

HTML = f'''<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family: "Fredoka"; src: url("assets/fredoka.ttf") format("truetype"); font-weight: 300 700; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #141f4a; }}
#root {{ position: relative; width: 100%; height: 100%; font-family: "Fredoka", "Noto Color Emoji"; }}
.plano {{ position: absolute; inset: 0; overflow: hidden; }}
svg.lienzo {{ position: absolute; inset: 0; width: 1080px; height: 1920px; }}
.cap {{ position: absolute; left: 0; right: 0; top: 1140px; display: flex; justify-content: center; z-index: 10; }}
@font-face {{ font-family: "Montserrat"; src: url("assets/montserrat.ttf") format("truetype"); font-weight: 100 900; }}
.cap div {{ font-family: "Montserrat"; font-weight: 900; font-size: 84px; line-height: 1.12; letter-spacing: -1px; text-transform: uppercase; color: #fff; text-align: center; max-width: 900px; }}
.cap span {{ display: inline-block; padding: 2px 16px 8px; border-radius: 20px; -webkit-text-stroke: 13px {INK}; paint-order: stroke fill; text-shadow: 0 8px 0 {INK}, 0 0 30px rgba(0,0,0,.35); }}
.cap .k {{ color: #ffd23f; }}
.movil {{ position: absolute; left: 210px; top: 290px; width: 660px; height: 800px; background: #0d0d0f; border-radius: 70px; padding: 22px; box-shadow: 0 30px 50px rgba(0,0,0,.35); }}
.mhead {{ display: flex; align-items: center; gap: 18px; background: #075e54; color: #fff; border-radius: 50px 50px 0 0; padding: 26px 30px; }}
.mav {{ width: 70px; height: 70px; border-radius: 35px; background: #cfe8e3; color: #075e54; font-weight: 700; font-size: 40px; display: flex; align-items: center; justify-content: center; }}
.mtit {{ font-weight: 600; font-size: 40px; display: flex; flex-direction: column; }} .mtit small {{ font-size: 26px; opacity: .8; font-weight: 400; }}
.mchat {{ background: #ece5dd; height: 650px; border-radius: 0 0 50px 50px; padding: 30px 26px; display: flex; flex-direction: column; gap: 22px; justify-content: flex-end; }}
.msg {{ max-width: 82%; font-size: 40px; font-weight: 500; line-height: 1.18; padding: 20px 26px; border-radius: 30px; color: {INK}; box-shadow: 0 4px 0 rgba(0,0,0,.12); }}
.msg.izq {{ background: #fff; align-self: flex-start; border-top-left-radius: 6px; }}
.msg.der {{ background: #ffe0c7; align-self: flex-end; border-top-right-radius: 6px; border: 4px solid {NAR}; }}
.botones {{ display: flex; gap: 18px; justify-content: flex-end; }} .boton {{ background: {NAR}; color: #fff; font-weight: 700; font-size: 38px; padding: 14px 26px; border-radius: 26px; border: 5px solid {INK}; }}
.cartel {{ position: absolute; top: 290px; right: 110px; background: #2ea85a; color: #fff; font-weight: 700; font-size: 110px; padding: 6px 40px 16px; border: 9px solid {INK}; border-radius: 34px; box-shadow: 0 14px 0 rgba(0,0,0,.25); }}
.bocadillo {{ position: absolute; top: 300px; left: 130px; right: 130px; background: #fff; color: {INK}; font-weight: 700; font-size: 70px; text-align: center; padding: 24px 30px; border: 9px solid {INK}; border-radius: 50px; }}
.etiq {{ position: absolute; top: 820px; right: 90px; width: 560px; text-align: center; color: #fff; font-weight: 700; font-size: 60px; -webkit-text-stroke: 10px {INK}; paint-order: stroke fill; }}
.aviso {{ position: absolute; top: 300px; left: 110px; right: 110px; background: #fff; border-radius: 40px; padding: 30px 36px; font-weight: 600; font-size: 46px; color: {INK}; box-shadow: 0 20px 40px rgba(0,0,0,.35); border-left: 18px solid {NAR}; }}
.aviso b {{ display: block; font-size: 30px; color: {NAR}; margin-bottom: 8px; }}
.sello {{ position: absolute; top: 930px; left: 0; right: 0; margin: auto; width: 640px; text-align: center; color: #2ea85a; font-weight: 700; font-size: 76px; border: 12px solid #2ea85a; border-radius: 24px; background: rgba(255,255,255,.85); }}
.marca {{ position: absolute; top: 300px; left: 0; right: 0; display: flex; justify-content: center; align-items: center; gap: 20px; font-weight: 700; font-size: 90px; color: {INK}; }}
.marca img {{ width: 110px; height: 110px; }}
.ctab {{ position: absolute; top: 470px; left: 0; right: 0; margin: auto; width: 760px; text-align: center; background: {NAR}; color: #fff; font-weight: 700; font-size: 74px; padding: 18px 0 26px; border: 10px solid {INK}; border-radius: 40px; box-shadow: 0 14px 0 {INK}; }}
.ctab b {{ color: #fff3c4; }}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
{chr(10).join(clips)}
{chr(10).join(caps)}
<audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-duration="{T}" data-volume="1" data-track-index="11"></audio>
<audio id="musica" class="clip" src="assets/musica.mp3" data-start="0" data-duration="{T}" data-volume="0.08" data-fade-out="1" data-track-index="12"></audio>
{chr(10).join(sfx)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(JS)}
{chr(10).join(cj)}
window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>'''

# ---------------------------------------------------------------- 4. proyecto, render, sonido y hoja de revisión
if os.path.exists(P): shutil.rmtree(P)
subprocess.run(["node", CLI, "init", P, "--non-interactive", "--skip-skills", "--resolution", "portrait"], env=ENV, check=True, capture_output=True)
A = f"{P}/assets"; os.makedirs(A, exist_ok=True)
SFXD = os.path.join(REPO, ".claude/skills/media-use/audio/assets/sfx")
for f in ("notification.mp3", "error.mp3", "sparkle.mp3", "pop.mp3", "impact-bass-1.mp3", "whoosh-short.mp3"): shutil.copy(f"{SFXD}/{f}", A)
for f in ("caja.wav", "fredoka.ttf", "montserrat.ttf"): shutil.copy(os.path.join(REPO, "generador/assets_2p", f), A)
for f in ("ring.wav", "logo.svg"): shutil.copy(os.path.join(REPO, "propios/fontanero-empanao/assets", f), A)
mus = os.path.expanduser(H.get("musica", "~/musica/623.mp3"))
if not os.path.exists(mus):
    subprocess.run(["curl", "-sL", "-o", f"{A}/musica.mp3", "https://assets.mixkit.co/music/623/623.mp3"], check=True)
else:
    shutil.copy(mus, f"{A}/musica.mp3")
shutil.copy(f"{WORK}/voz.wav", A)
open(f"{P}/index.html", "w").write(HTML)
r = subprocess.run(["node", CLI, "render", "--fps", "30", "--quality", "high", "-o", f"{WORK}/crudo.mp4"], cwd=P, env=ENV, capture_output=True, text=True)
if r.returncode: print(r.stdout[-3000:], r.stderr[-2000:]); sys.exit(1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/crudo.mp4", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
# hoja: un fotograma por plano (en la palabra clave) con su número y tiempo
hoja = OUT.rsplit(".", 1)[0] + "_revision.jpg"
ins, labels = [], []
for tr in trozos:
    tm = min(tr["t1"] - 0.05, t_clave(tr["i"]) + 0.25)
    f = f"{WORK}/h{tr['i']:02d}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{tm:.2f}", "-i", OUT, "-frames:v", "1", "-vf",
                    f"scale=270:-1,drawbox=y=0:h=34:color=black@0.7:t=fill,drawtext=fontfile={A}/fredoka.ttf:text='{tr['i']+1}  {tm:.1f}s':x=8:y=6:fontsize=22:fontcolor=white", f], check=True)
    ins += ["-i", f]
n = len(trozos); cols = 7; rows = -(-n // cols)
lay = "|".join(f"{(k % cols) * 270}_{(k // cols) * 480}" for k in range(n))
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", f"xstack=inputs={n}:layout={lay}:fill=black", "-frames:v", "1", hoja], check=True)
json.dump({"T": T, "planos": [{k: v for k, v in tr.items() if k != "crudo"} for tr in trozos], "words": WORDS},
          open(OUT.rsplit(".", 1)[0] + "_tiempos.json", "w"), ensure_ascii=False, indent=0)
for x in avisos: print("AVISO PRONUNCIACIÓN", x)
print("voz:", ", ".join(sorted(m for m in MOTORES if m)))
print("ok", OUT, "T", T, "planos", n, "dur media plano", round(T / n, 2), "subtítulos", len(grupos))
