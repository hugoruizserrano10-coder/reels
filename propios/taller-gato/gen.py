"""Reel "El gato recepcionista del taller" (29-nov, franja N). Historia absurda propia con la estructura de
GUIA_REEL.md (gancho en movimiento, segundo gancho, regla de tres, giro, final en bucle). Dibujo, guion y voz propios.
Uso: python3 gen.py carpeta (con voz.json y p/ dentro)."""
import json, sys, re
BASE = sys.argv[1]
v = json.load(open(f"{BASE}/voz.json")); T = v["T"]; TR = v["trozos"]; W = v["words"]
INK = "#1d1b19"
src_f = open("/home/claude/reels/propios/fontanero-empanao/gen.py").read()
exec(src_f[src_f.index("def paco"):src_f.index("tienda = ")])
def ini(esc): return min(t["t0"] for t in TR if t["esc"] == esc)
def tw(frag, n=0, tr=None):
    hits = [w for w in W if frag.lower() in w["w"].lower() and (tr is None or w["tr"] == tr)]
    return hits[n]["t0"]
ST = [0] + [ini(e) - 0.22 for e in range(1, 8)] + [T]
SC = {e: (round(ST[e], 3), round(ST[e + 1], 3)) for e in range(8)}
def clip(e, inner, extra=""):
    a, b = SC[e]
    return f'<div id="s{e}" class="esc clip" data-start="{a}" data-duration="{b-a:.3f}" data-track-index="0"{extra}>{inner}</div>'

# ---------------- subtítulos: 1-3 palabras, palabra activa en naranja, tercio central ----------------
pages = []
for tr in TR:
    if tr["esc"] == 2 or tr["fx"] == "gato" or tr["i"] == 10: continue  # 12: lo cuenta el móvil de la recepcionista
    ws = [w for w in W if w["tr"] == tr["i"]]; cur = []
    for i, w in enumerate(ws):
        cur.append(w)
        largo = len(" ".join(x["w"] for x in cur)); sig = len(ws[i + 1]["w"]) + 1 if i + 1 < len(ws) else 0
        if len(cur) == 3 or largo + sig > 14 or (w["w"][-1] in ".,?:" and (len(cur) > 1 or len(w["w"]) > 5)) or i == len(ws) - 1:
            pages.append(cur); cur = []
caps_html, caps_js = [], []
for k, p in enumerate(pages):
    t0 = p[0]["t0"] - 0.05
    sig = pages[k + 1][0]["t0"] - 0.05 if k + 1 < len(pages) else T
    t1 = min(sig, p[-1]["t1"] + 0.35)
    spans = "".join(f'<b id="c{k}w{j}">{re.sub(r"[.,:;]$", "", w["w"]).upper()}</b> ' for j, w in enumerate(p))
    caps_html.append(f'<div id="cap{k}" class="cap clip" data-start="{t0:.3f}" data-duration="{t1-t0:.3f}" data-track-index="9"><span>{spans.strip()}</span></div>')
    caps_js.append(f'tl.fromTo("#cap{k} span", {{ scale: 0.78, y: 14 }}, {{ scale: 1, y: 0, duration: 0.16, ease: "back.out(2.6)" }}, {t0:.3f});')
    for j, w in enumerate(p):
        caps_js.append(f'tl.set("#c{k}w{j}", {{ color: "#ff8a3d" }}, {w["t0"]:.3f});')
        if j: caps_js.append(f'tl.set("#c{k}w{j-1}", {{ color: "#ffffff" }}, {w["t0"]:.3f});')

# ---------------- dibujos ----------------
NAR = "#f0a04b"; NAR2 = "#d9822b"
def gato(id_, cara="normal"):
    if cara == "dormido":
        ojos = f'<path d="M-50 -265 Q-32 -250 -14 -265 M14 -265 Q32 -250 50 -265" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
        boca = f'<path d="M-10 -222 Q0 -214 10 -222" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    elif cara == "miau":
        ojos = f'<circle cx="-32" cy="-268" r="16" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="32" cy="-268" r="16" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="-30" cy="-266" r="8" fill="{INK}"/><circle cx="34" cy="-266" r="8" fill="{INK}"/>'
        boca = f'<ellipse cx="0" cy="-215" rx="18" ry="22" fill="#a33" stroke="{INK}" stroke-width="5"/>'
    else:
        ojos = f'<ellipse cx="-32" cy="-268" rx="13" ry="17" fill="#c8e05a" stroke="{INK}" stroke-width="5"/><ellipse cx="32" cy="-268" rx="13" ry="17" fill="#c8e05a" stroke="{INK}" stroke-width="5"/><rect x="-35" y="-280" width="6" height="24" rx="3" fill="{INK}"/><rect x="29" y="-280" width="6" height="24" rx="3" fill="{INK}"/>'
        boca = f'<path d="M-16 -220 Q-8 -210 0 -220 Q8 -210 16 -220" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    return f'''<g class="mano">
      <g id="{id_}cola"><path d="M80 -40 Q200 -40 190 -170 Q185 -230 150 -240" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round"/><path d="M80 -40 Q200 -40 190 -170 Q185 -230 150 -240" fill="none" stroke="{NAR}" stroke-width="30" stroke-linecap="round"/></g>
      <ellipse cx="0" cy="-110" rx="115" ry="120" fill="{NAR}" stroke="{INK}" stroke-width="8"/>
      <ellipse cx="0" cy="-90" rx="60" ry="80" fill="#fbe3c4"/>
      <path d="M-95 -170 Q-70 -160 -60 -140 M95 -170 Q70 -160 60 -140 M-110 -110 Q-85 -100 -75 -80 M110 -110 Q85 -100 75 -80" fill="none" stroke="{NAR2}" stroke-width="10" stroke-linecap="round"/>
      <path d="M-80 -320 L-70 -400 L-20 -340 Z M80 -320 L70 -400 L20 -340 Z" fill="{NAR}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>
      <path d="M-68 -335 L-63 -380 L-38 -345 Z M68 -335 L63 -380 L38 -345 Z" fill="#f4b6a6"/>
      <ellipse cx="0" cy="-255" rx="95" ry="82" fill="{NAR}" stroke="{INK}" stroke-width="8"/>
      <path d="M-20 -330 L-14 -300 M0 -334 L0 -302 M20 -330 L14 -300" stroke="{NAR2}" stroke-width="8" stroke-linecap="round"/>
      {ojos}
      <path d="M-9 -238 L9 -238 L0 -228 Z" fill="#e57a8a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
      {boca}
      <path d="M-30 -232 L-110 -248 M-30 -224 L-112 -222 M30 -232 L110 -248 M30 -224 L112 -222" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="45" cy="-8" rx="38" ry="22" fill="{NAR}" stroke="{INK}" stroke-width="7"/>
      <g id="{id_}pata"><ellipse cx="-45" cy="-8" rx="38" ry="22" fill="{NAR}" stroke="{INK}" stroke-width="7"/></g>
    </g>'''

def movil(id_, rot=-12):
    return f'''<g transform="translate(330 1420) rotate({rot})"><g id="{id_}" class="mano"><rect x="-48" y="-85" width="96" height="170" rx="18" fill="{INK}"/><rect x="-37" y="-70" width="74" height="140" rx="12" fill="#6fd08c"/>
      <path d="M-14 -14 Q-14 -30 0 -30 L6 -30 L10 -18 L2 -12 Q4 0 14 8 L22 2 L32 8 L30 18 Q20 30 0 18 Q-14 6 -14 -14 Z" fill="#fff"/>
      <g id="{id_}ondas"><path d="M-75 -40 Q-95 0 -75 40 M75 -40 Q95 0 75 40 M-100 -60 Q-128 0 -100 60 M100 -60 Q128 0 100 60" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g></g></g>'''

def fondo(rotulo="TALLER MANOLO", col="#e8692e"):
    return f'''<g class="mano"><rect width="1080" height="1920" fill="#c9d3d8"/>
      {''.join(f'<path d="M0 {y} L1080 {y}" stroke="#b9c4ca" stroke-width="6"/>' for y in range(80, 1500, 140))}
      <rect x="560" y="880" width="420" height="300" rx="10" fill="#9aa7ae" stroke="{INK}" stroke-width="8"/>
      {''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#6f7c83"/>' for x in range(600, 960, 60) for y in range(920, 1160, 60))}
      <path d="M620 930 L620 1060 M600 930 L640 930 M720 920 Q700 990 730 1080 M830 940 L880 1080 M810 940 L900 940" stroke="{INK}" stroke-width="12" stroke-linecap="round" fill="none"/>
      {''.join(f'<ellipse cx="190" cy="{y}" rx="120" ry="44" fill="#2b2b2b" stroke="{INK}" stroke-width="8"/><ellipse cx="190" cy="{y}" rx="50" ry="18" fill="#777"/>' for y in (1440, 1360, 1280, 1200))}
      <rect x="120" y="640" width="840" height="130" rx="18" fill="{col}" stroke="{INK}" stroke-width="9"/>
      <text x="540" y="735" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="84" fill="#fffaf2">{rotulo}</text></g>'''

def mesa(placa="RECEPCIÓN"):
    return f'''<g class="mano"><rect x="60" y="1500" width="960" height="60" rx="10" fill="#9b6b48" stroke="{INK}" stroke-width="9"/>
      <rect x="100" y="1560" width="880" height="400" fill="#8a5d3d" stroke="{INK}" stroke-width="9"/>
      <rect x="330" y="1620" width="420" height="80" rx="10" fill="#e9dcc3" stroke="{INK}" stroke-width="6"/>
      <text x="540" y="1675" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="{INK}">{placa}</text></g>'''

def recep(e, cara="normal", con_movil=True, extra=""):
    m = movil(f"mv{e}") if con_movil else ""
    return f'''<svg data-layout-allow-overflow class="lienzo" viewBox="0 0 1080 1920"><g id="cam{e}">{fondo()}{mesa("MICHI · RECEPCIÓN")}
      <g transform="translate(700 1505)"><g id="gt{e}">{gato(f"g{e}", cara)}</g></g>{m}{extra}</g></svg>'''

crash = '<g id="crash3" opacity="0" class="mano"><g transform="translate(330 1800)"><path d="M0 -120 L30 -40 L110 -70 L60 0 L130 50 L40 50 L30 130 L-20 60 L-100 110 L-60 30 L-140 0 L-60 -30 L-110 -100 L-30 -60 Z" fill="#ffd24a" stroke="#1d1b19" stroke-width="8"/><text x="0" y="22" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="58" fill="#1d1b19">CRASH</text></g></g>'
badge = '<g id="badge4" opacity="0"><circle cx="440" cy="1290" r="70" fill="#c0392b" stroke="#1d1b19" stroke-width="8"/><text id="nwa" x="440" y="1314" text-anchor="middle" font-family="Inter" font-weight="900" font-size="66" fill="#fff">1</text></g>'
zzz = '<text id="zzz4" x="780" y="1060" font-family="Oswald" font-weight="700" font-size="80" fill="#1d1b19">z Z z</text>'
miau = '<g id="miau5" opacity="0"><g transform="translate(330 1000)"><path d="M0 0 L420 0 Q450 0 450 30 L450 150 Q450 180 420 180 L330 180 L380 250 L250 180 L0 180 Q-30 180 -30 150 L-30 30 Q-30 0 0 0 Z" fill="#fff" stroke="#1d1b19" stroke-width="9" class="mano"/><text x="210" y="125" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="96" fill="#1d1b19">¡MIAU!</text></g></g>'

vecino = paco("pacoV", "normal").replace("#e8692e", "#f2c230").replace("#5b7fa6", "#7c9a7e").replace("#4f6e93", "#5d7f60")
enfrente = f'''<svg data-layout-allow-overflow class="lienzo" viewBox="0 0 1080 1920"><g id="cam6">{fondo("TALLER DE ENFRENTE", "#2e9e57")}
      <g transform="translate(120 860) scale(1.0)"><g id="vec6">{vecino}</g></g>
      <g class="mano"><g transform="translate(420 1180)"><path d="M0 0 L70 0 L62 90 L8 90 Z" fill="#fff" stroke="{INK}" stroke-width="7"/><path d="M70 20 Q100 25 95 55 Q90 75 66 70" fill="none" stroke="{INK}" stroke-width="7"/><path d="M20 -20 Q30 -45 22 -70 M45 -20 Q55 -45 47 -70" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g></g>
      {mesa("RECEPCIÓN")}</g></svg>'''

hook = '<div class="pregunta" id="preg0">¿Un <em>gato</em> de recepcionista en un taller?</div>'
fin = '<div class="pregunta" id="preg7">Envíaselo a alguien que tenga un <em>taller</em></div><div id="marca"><img src="assets/logo.svg" alt="" />norte.local</div>'

movilIA = f'''<div id="movilIA"><div class="mtop">Recepcionista IA <i>● en línea</i></div>
      <div class="mi" id="mi0"><s>📞</s>Llamada atendida</div>
      <div class="mi" id="mi1"><s>💬</s>WhatsApp contestado</div>
      <div class="mi" id="mi2"><s>📅</s>Cita agendada</div>
      <div class="mi24" id="mi3">24 h · 7 días</div></div>'''


E = {}
E[0] = clip(0, recep(0) + hook)
E[1] = clip(1, recep(1, extra='<g id="cont1" opacity="0"><rect x="150" y="1040" width="230" height="120" rx="18" fill="#c0392b" stroke="#1d1b19" stroke-width="8"/><text x="265" y="1127" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="80" fill="#fff">-11</text></g>') + '<div class="tag">DÍA 1 · RECEPCIONISTA NUEVO</div>')
E[2] = clip(2, recep(2) + '<div id="grande">Y lo peor… todavía <em>no había pasado</em></div>')
E[3] = clip(3, recep(3, extra=crash) + '<div class="intento">INTENTO 1</div>')
E[4] = clip(4, recep(4, "dormido", con_movil=False, extra=badge + zzz) + '<div class="intento">INTENTO 2</div>')
E[5] = clip(5, recep(5, extra=miau) + '<div class="intento">INTENTO 3</div><div class="pegat rojo" id="peg5">CLIENTE PERDIDO ✗</div>')
E[6] = clip(6, enfrente + movilIA + '<div class="tag">MIENTRAS TANTO, ENFRENTE…</div>')
E[7] = clip(7, recep(7) + fin)

t_once = tw("once"); t_cli1 = tw("clientes", tr=1); t_pasado = tw("pasado")
t_sono = tw("sonó"); t_tiro = tw("tiró"); t_wa = tw("cuarenta"); t_durm = tw("durmió")
t_cogio = tw("cogió"); t_miau = [t for t in TR if t["fx"] == "gato"][0]["t0"]; t_cli5 = tw("cliente", tr=7)
t_secreto = tw("secreto"); t_coge = tw("coge", tr=10); t_cont = tw("contesta"); t_agenda = tw("agenda"); t_24 = tw("veinticuatro")
s5, s6, s7 = SC[5][0], SC[6][0], SC[7][0]

sfx = []
def fx(nombre, t, vol=0.6, dur=1.0):
    sfx.append(f'<audio id="fx{len(sfx)}" class="clip" src="assets/{nombre}" data-start="{max(0,t):.3f}" data-duration="{dur}" data-volume="{vol}" data-track-index="{12+len(sfx)}"></audio>')
for e in range(1, 8):
    if e != 2: fx("whoosh.mp3", SC[e][0] - 0.12, 0.45, 0.6)
fx("ring.wav", 0.0, 0.22, 1.4); fx("ring.wav", SC[1][0] + 0.3, 0.2, 1.4); fx("pop.mp3", t_once, 0.5, 0.4)
fx("impact-bass-1.mp3", SC[2][0] + 0.05, 0.75, 1.2); fx("impact-bass-2.mp3", t_pasado, 0.55, 1.2)
fx("ring.wav", t_sono - 0.1, 0.25, 1.2); fx("boing.wav", t_tiro + 0.05, 0.6, 0.6); fx("impact-bass-1.mp3", t_tiro + 0.33, 0.6, 0.8)
fx("notification.mp3", t_wa, 0.4, 0.6); fx("notification.mp3", t_wa + 0.5, 0.4, 0.6); fx("notification.mp3", t_wa + 1.0, 0.4, 0.6)
fx("ring.wav", t_cogio - 0.4, 0.22, 1.2); fx("pop.mp3", t_miau, 0.5, 0.4); fx("error.mp3", t_cli5 + 0.2, 0.55, 0.8)
fx("riser.mp3", s6 - 2.2, 0.45, 2.3)
fx("impact-bass-2.mp3", t_secreto, 0.8, 1.2)
for t in (t_coge, t_cont, t_agenda, t_24): fx("pop.mp3", t, 0.5, 0.4)
fx("sparkle.mp3", t_24 + 0.2, 0.4, 1.0)
fx("ring.wav", s7 + 0.1, 0.18, 1.2)

js = []
J = js.append
def punch(sel, t, s=1.12, o="50% 45%", d=0.22):
    J(f'tl.fromTo("{sel}", {{ scale: 1 }}, {{ scale: {s}, transformOrigin: "{o}", duration: {d}, ease: "back.out(2)" }}, {t:.3f});')
def shake(sel, t, n=5, a=12):
    J(f'tl.fromTo("{sel}", {{ x: 0 }}, {{ x: {a}, duration: 0.04, yoyo: true, repeat: {n}, ease: "none" }}, {t:.3f});')
def vida(e, a, b, ring=True):
    n = max(1, int((b - a) / 0.4))
    J(f'tl.to("#g{e}cola", {{ rotation: 14, svgOrigin: "80 -40", duration: 0.4, yoyo: true, repeat: {n}, ease: "sine.inOut" }}, {a:.3f});')
    if ring:
        J(f'tl.fromTo("#mv{e}", {{ rotation: -6 }}, {{ rotation: 6, svgOrigin: "0 80", duration: 0.05, yoyo: true, repeat: {int((b-a)/0.05)}, ease: "none" }}, {a:.3f});')
        J(f'tl.to("#mv{e}ondas", {{ opacity: 0.15, duration: 0.12, yoyo: true, repeat: {int((b-a)/0.12)} }}, {a:.3f});')
def zarpazo(e, t, reps=1):
    J(f'tl.to("#g{e}pata", {{ x: -150, y: -30, duration: 0.14, yoyo: true, repeat: {2*reps-1}, ease: "power2.inOut" }}, {t:.3f});')
# 0. Gancho en movimiento: el móvil suena y el gato le da con la pata
J('tl.fromTo("#cam0", { scale: 1.2, transformOrigin: "50% 75%" }, { scale: 1.04, duration: 1.6, ease: "power2.out" }, 0);')
vida(0, 0, SC[0][1])
zarpazo(0, 0.5, 3)
J('tl.fromTo("#preg0", { scale: 0.85, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2.4)" }, 0.05);')
punch("#cam0", tw("gato") - 0.05, 1.14, "65% 70%", 0.3)
# 1. Presentación + contador
J(f'tl.fromTo("#cam1", {{ scale: 1.1, transformOrigin: "60% 70%" }}, {{ scale: 1, duration: 0.5, ease: "power2.out" }}, {SC[1][0]:.3f});')
J(f'tl.fromTo("#s1 .tag", {{ x: -900 }}, {{ x: 0, duration: 0.3, ease: "power3.out" }}, {SC[1][0]+0.2:.3f});')
vida(1, SC[1][0], SC[1][1], ring=False)
J(f'tl.fromTo("#cont1", {{ opacity: 0, scale: 0.4, svgOrigin: "265 1100" }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {t_once:.3f});')
punch("#cam1", t_cli1 - 0.05, 1.1, "50% 70%")
# 2. Segundo gancho
J(f'tl.fromTo("#s2 svg", {{ filter: "saturate(1)" }}, {{ filter: "saturate(0.15) brightness(0.7)", duration: 0.15 }}, {SC[2][0]:.3f});')
J(f'tl.fromTo("#grande", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "power4.out" }}, {SC[2][0]+0.05:.3f});')
shake("#s2", SC[2][0] + 0.05, 7, 16); J(f'tl.fromTo("#grande em", {{ scale: 0.8 }}, {{ scale: 1.08, duration: 0.25, ease: "back.out(3)" }}, {t_pasado:.3f});'); shake("#s2", t_pasado, 5, 10)
# 3. Intento 1: lo tira de la mesa
J(f'tl.fromTo("#cam3", {{ scale: 1.15, transformOrigin: "50% 75%" }}, {{ scale: 1, duration: 0.6, ease: "power2.out" }}, {SC[3][0]:.3f});')
J(f'tl.fromTo("#s3 .intento", {{ y: -200 }}, {{ y: 0, duration: 0.3, ease: "back.out(2)" }}, {SC[3][0]+0.1:.3f});')
vida(3, SC[3][0], t_tiro - 0.2)
zarpazo(3, t_tiro - 0.25, 1)
J(f'tl.to("#mv3", {{ x: -260, y: 520, rotation: -220, svgOrigin: "0 0", duration: 0.45, ease: "power2.in" }}, {t_tiro - 0.12:.3f});')
J(f'tl.fromTo("#crash3", {{ opacity: 0, scale: 0.3, svgOrigin: "330 1800" }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(3)" }}, {t_tiro + 0.33:.3f});')
shake("#cam3", t_tiro + 0.33, 5, 12)
# 4. Intento 2: duerme encima de los WhatsApps
J(f'tl.fromTo("#cam4", {{ scale: 1.12, transformOrigin: "60% 75%" }}, {{ scale: 1, duration: 0.6, ease: "power2.out" }}, {SC[4][0]:.3f});')
J(f'tl.fromTo("#s4 .intento", {{ y: -200 }}, {{ y: 0, duration: 0.3, ease: "back.out(2)" }}, {SC[4][0]+0.1:.3f});')
J(f'tl.to("#gt4", {{ scaleY: 0.97, svgOrigin: "0 0", duration: 0.9, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {SC[4][0]:.3f});')
J(f'tl.set("#badge4", {{ opacity: 1 }}, {t_wa - 0.1:.3f});')
J(f'const wa = {{ n: 1 }}; tl.to(wa, {{ n: 47, duration: 1.3, ease: "power1.in", onUpdate: () => {{ document.querySelector("#nwa").textContent = Math.round(wa.n); }} }}, {t_wa - 0.1:.3f});')
J(f'tl.fromTo("#badge4", {{ scale: 0.9 }}, {{ scale: 1.15, svgOrigin: "440 1290", duration: 0.12, yoyo: true, repeat: 9 }}, {t_wa:.3f});')
J(f'tl.fromTo("#zzz4", {{ y: 0, opacity: 0.3 }}, {{ y: -60, opacity: 1, duration: 1.0, repeat: 3, ease: "sine.out" }}, {SC[4][0]:.3f});')
punch("#cam4", t_durm - 0.05, 1.14, "62% 72%")
# 5. Intento 3: ¡Miau!
J(f'tl.fromTo("#cam5", {{ scale: 1.12, transformOrigin: "50% 75%" }}, {{ scale: 1, duration: 0.6, ease: "power2.out" }}, {s5:.3f});')
J(f'tl.fromTo("#s5 .intento", {{ y: -200 }}, {{ y: 0, duration: 0.3, ease: "back.out(2)" }}, {s5+0.1:.3f});')
vida(5, s5, t_cogio + 0.3)
J(f'tl.to("#mv5", {{ x: 200, y: -180, rotation: 25, svgOrigin: "0 0", duration: 0.35, ease: "back.out(1.6)" }}, {t_cogio:.3f});')
J(f'tl.fromTo("#miau5", {{ opacity: 0, scale: 0.4, svgOrigin: "540 1180" }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.6)" }}, {t_miau - 0.05:.3f});')
punch("#cam5", t_miau - 0.05, 1.16, "60% 60%"); shake("#cam5", t_miau, 5, 10)
J(f'tl.to("#miau5", {{ opacity: 0, duration: 0.15 }}, {t_cli5 - 0.25:.3f});')
J(f'tl.fromTo("#peg5", {{ scale: 0, rotation: 20 }}, {{ scale: 1, rotation: -5, duration: 0.3, ease: "back.out(3)" }}, {t_cli5:.3f});')
# 6. Giro: la recepcionista IA
J(f'tl.fromTo("#cam6", {{ scale: 1.1, transformOrigin: "40% 60%" }}, {{ scale: 1, duration: 0.5, ease: "power2.out" }}, {s6:.3f});')
J(f'tl.fromTo("#s6 .tag", {{ x: -900 }}, {{ x: 0, duration: 0.3, ease: "power3.out" }}, {s6+0.2:.3f});')
punch("#cam6", t_secreto - 0.05, 1.14, "35% 55%", 0.25); shake("#cam6", t_secreto, 5, 10)
J(f'tl.fromTo("#movilIA", {{ y: 1300, rotation: 8 }}, {{ y: 0, rotation: -3, duration: 0.45, ease: "back.out(1.4)" }}, {t_secreto + 0.55:.3f});')
J(f'tl.to("#cam6", {{ scale: 1, duration: 0.3 }}, {t_secreto + 0.55:.3f});')
for i, t in enumerate((t_coge, t_cont, t_agenda, t_24)):
    J(f'tl.fromTo("#mi{i}", {{ x: -60, opacity: 0, scale: 0.9 }}, {{ x: 0, opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.2)" }}, {t - 0.05:.3f});')
# 7. Bucle: misma escena que el fotograma 0
J(f'tl.fromTo("#cam7", {{ scale: 1.04, transformOrigin: "50% 75%" }}, {{ scale: 1.18, duration: {T - s7:.2f}, ease: "power1.inOut" }}, {s7:.3f});')
vida(7, s7, T)
zarpazo(7, s7 + 0.6, 2)
J(f'tl.fromTo("#preg7", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {tw("Envíaselo"):.3f});')
J(f'tl.fromTo("#marca", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {tw("Envíaselo")+0.4:.3f});')
J(f'tl.to("#grano", {{ backgroundPosition: "137px 91px", duration: 0.08, repeat: {int(T/0.08)}, ease: "steps(1)" }}, 0);')

html = f'''<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --tinta: {INK}; --naranja: #e8692e; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #f0eee6; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Inter"; }}
      .esc {{ position: absolute; inset: 0; overflow: hidden; }}
      .esc > div[id^="s3"] {{ position: absolute; inset: 0; }}
      svg.lienzo {{ position: absolute; inset: 0; width: 1080px; height: 1920px; }}
      .mano {{ filter: url(#lapiz); }}
      .cap {{ position: absolute; left: 0; right: 0; top: 880px; display: flex; justify-content: center; z-index: 5; }}
      .cap span {{ display: inline-block; background: var(--tinta); color: #fff; font-family: "Oswald"; font-weight: 700; font-size: 76px; letter-spacing: 1px; padding: 4px 28px 12px; border-radius: 18px; transform-origin: 50% 60%; }}
      .cap b {{ font-weight: 700; }}
      .pregunta {{ position: absolute; top: 310px; left: 100px; right: 100px; text-align: center; font-family: "Oswald"; font-weight: 700; font-size: 74px; line-height: 1.04; color: #fff; text-shadow: 0 6px 0 var(--tinta), 0 0 24px rgba(0,0,0,.35); -webkit-text-stroke: 3px var(--tinta); }}
      .pregunta em {{ font-style: normal; color: #ffb02e; }}
      .directo {{ position: absolute; top: 600px; left: 110px; background: #c0392b; color: #fff; font-weight: 900; font-size: 38px; padding: 8px 20px; border-radius: 8px; display: flex; align-items: center; gap: 12px; border: 4px solid var(--tinta); }}
      .directo i {{ width: 18px; height: 18px; border-radius: 9px; background: #fff; }}
      .rotulo {{ position: absolute; left: 100px; right: 100px; top: 950px; border: 6px solid var(--tinta); border-radius: 14px; overflow: hidden; }}
      .rotulo .r1 {{ background: #c0392b; color: #fff; font-family: "Oswald"; font-weight: 700; font-size: 44px; padding: 4px 22px; }}
      .rotulo .r2 {{ background: #fffaf2; color: var(--tinta); font-family: "Oswald"; font-weight: 700; font-size: 44px; padding: 8px 22px; }}
      .tag {{ position: absolute; top: 280px; left: 100px; background: #ffb02e; color: var(--tinta); font-family: "Oswald"; font-weight: 700; font-size: 50px; padding: 6px 24px; border: 5px solid var(--tinta); border-radius: 12px; }}
      .intento {{ position: absolute; top: 310px; left: 100px; background: var(--tinta); color: #ffb02e; font-family: "Oswald"; font-weight: 700; font-size: 54px; padding: 2px 24px 6px; border-radius: 12px; }}
      .intento::before {{ content: ""; }}
      #grande {{ position: absolute; top: 520px; left: 70px; right: 70px; text-align: center; font-family: "Oswald"; font-weight: 700; font-size: 136px; line-height: 1.02; color: #fff; -webkit-text-stroke: 4px var(--tinta); text-shadow: 0 8px 0 var(--tinta); }}
      #grande em {{ font-style: normal; color: #ffb02e; display: inline-block; }}
      .pegat {{ position: absolute; right: 150px; top: 760px; background: #2e9e57; color: #fff; font-family: "Oswald"; font-weight: 700; font-size: 66px; padding: 6px 26px; border: 6px solid var(--tinta); border-radius: 16px; }}
      .pegat.rojo {{ background: #c0392b; top: 1010px; left: 120px; right: auto; }}
      #movilIA {{ position: absolute; left: 160px; right: 200px; top: 640px; height: 760px; background: #fffaf2; border: 12px solid var(--tinta); border-radius: 64px; padding: 50px 40px; box-shadow: 0 18px 0 rgba(0,0,0,.25); z-index: 4; }}
      .mtop {{ font-weight: 900; font-size: 46px; color: var(--tinta); margin-bottom: 30px; }}
      .mtop i {{ display: block; font-style: normal; font-size: 30px; color: #2e9e57; }}
      .mi {{ display: flex; align-items: center; gap: 20px; background: #e9f5ec; border: 5px solid var(--tinta); border-radius: 26px; height: 120px; margin-bottom: 22px; padding: 0 26px; font-weight: 800; font-size: 40px; color: var(--tinta); }}
      .mi s {{ text-decoration: none; font-size: 50px; }}
      .mi24 {{ text-align: center; font-family: "Oswald"; font-weight: 700; font-size: 70px; color: var(--naranja); }}
      #marca {{ position: absolute; top: 1730px; left: 0; right: 0; display: flex; align-items: center; justify-content: center; gap: 18px; font-weight: 900; font-size: 60px; color: var(--tinta); }}
      #marca {{ left: 250px; right: 250px; background: #fffaf2; border: 6px solid var(--tinta); border-radius: 22px; padding: 10px 0; z-index: 6; }} #marca img {{ width: 84px; height: 84px; }}
      #grano {{ position: absolute; inset: -40px; pointer-events: none; z-index: 20; opacity: 0.09; mix-blend-mode: multiply; background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>"); }}
      #vineta {{ position: absolute; inset: 0; pointer-events: none; z-index: 19; background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 60%, rgba(0,0,0,.22) 100%); }}
    </style>
  </head>
  <body>
    <svg width="0" height="0" style="position:absolute"><defs>
      <filter id="lapiz" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="r"/><feDisplacementMap in="SourceGraphic" in2="r" scale="5"/></filter>
      <linearGradient id="gcielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fc4e8"/><stop offset="1" stop-color="#d4eef7"/></linearGradient>
    </defs></svg>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
      {chr(10).join(E[e] for e in range(8))}
      {chr(10).join(caps_html)}
      <div id="vineta"></div><div id="grano"></div>
      <audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-duration="{T}" data-volume="1" data-track-index="10"></audio>
      <audio id="musica" class="clip" src="assets/musica.mp3" data-start="0" data-duration="{T}" data-media-start="0" data-volume="0.12" data-fade-out="1" data-track-index="11"></audio>
      {chr(10).join(sfx)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in js)}
      {chr(10).join("      " + x for x in caps_js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open(f"{BASE}/p/index.html", "w").write(html)
print("ok", T, "escenas", SC, "subtítulos", len(pages), "efectos", len(sfx))
