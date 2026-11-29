"""Clon (29-nov) del viral de @liquiddeath «Ever tried to source Liquid Death Mountain Water on your own?»
(TikTok, 4,9 M vistas, 6,25x su mediana). Estructura copiada: pregunta de teletienda «¿Alguna vez has intentado X tú solo?»
→ cadena de desgracias cada vez más absurdas, una cada 2-3 s, cada una con su plano («pero entonces… y… así que…»)
→ «¡Tiene que haber una forma mejor!» (en blanco y negro, como la teletienda) → «La hay.» con el producto sobre brillo
morado → eslogan doble en blanco y dorado sobre paisaje nocturno azul. Cambiado: Toni el electricista (personaje del
27-M) intenta coger todas las llamadas él solo; el producto es la recepcionista con IA («la jefa»). Dibujo, guion y voz
propios; nada del vídeo, la música ni la voz de Liquid Death. Uso: python3 gen.py carpeta (con voz.json y p/ dentro)."""
import json, sys, re
BASE = sys.argv[1] if len(sys.argv) > 1 else "/tmp/tele"
v = json.load(open(f"{BASE}/voz.json")); T = v["T"]; TR = v["trozos"]; W = v["words"]
INK = "#1d1b19"
R = "/home/claude/reels/"
s = open(R + "clones/zachking-mensaje/generar.py").read(); exec(s[s.index("def toni"):s.index("def despacho")])
s = open(R + "clones/zachking-mensaje/generar.py").read(); exec(s[s.index("movil = "):s.index("def nube")])

def ini(esc): return min(t["t0"] for t in TR if t["esc"] == esc)
def tw(frag, n=0, tr=None):
    hits = [w for w in W if frag.lower() in w["w"].lower() and (tr is None or w["tr"] == tr)]
    return hits[n]["t0"]
NE = 10
ST = [0] + [ini(e) - 0.18 for e in range(1, NE)] + [T]
SC = {e: (round(ST[e], 3), round(ST[e + 1], 3)) for e in range(NE)}
def clip(e, inner, cls=""):
    a, b = SC[e]
    return f'<div id="s{e}" class="esc clip {cls}" data-start="{a}" data-duration="{b-a:.3f}" data-track-index="0">{inner}</div>'

# ---------------- subtítulos (1-3 palabras, palabra activa en amarillo, tercio central) ----------------
W2 = []
i = 0
while i < len(W):
    w = W[i]; lw = w["w"].lower()
    if lw == "cuarenta" and i + 2 < len(W) and W[i + 2]["w"].lower() == "siete":
        W2.append({**w, "w": "47", "t1": W[i + 2]["t1"]}); i += 3; continue
    if lw == "norte" and i + 2 < len(W) and W[i + 1]["w"].lower() == "punto":
        W2.append({**w, "w": "NORTE.LOCAL" + ("." if W[i + 2]["w"].endswith(".") else ""), "t1": W[i + 2]["t1"]}); i += 3; continue
    if lw.startswith("veinticuatro"):
        W2.append({**w, "w": "24" + w["w"][len("veinticuatro"):]}); i += 1; continue
    W2.append(w); i += 1
SIN_CAP = {0, 8, 9, 12, 13}  # gancho, «¡Tiene que haber una forma mejor!», «La hay.» y el eslogan van en grande
pages = []
for tr in TR:
    if tr["i"] in SIN_CAP: continue
    ws = [w for w in W2 if w["tr"] == tr["i"]]; cur = []
    for i, w in enumerate(ws):
        cur.append(w)
        largo = len(" ".join(x["w"] for x in cur)); sig = len(ws[i + 1]["w"]) + 1 if i + 1 < len(ws) else 0
        if len(cur) == 3 or largo + sig > 14 or (w["w"][-1] in ".,?:!…" and (len(cur) > 1 or len(w["w"]) > 5)) or i == len(ws) - 1:
            pages.append((tr, cur)); cur = []
caps_html, caps_js = [], []
for k, (tr, p) in enumerate(pages):
    t0 = p[0]["t0"] - 0.05
    sig = pages[k + 1][1][0]["t0"] - 0.05 if k + 1 < len(pages) else T
    t1 = min(sig, p[-1]["t1"] + 0.35)
    spans = "".join(f'<b id="c{k}w{j}">{re.sub(r"[.,:;…]+$", "", w["w"]).upper()}</b> ' for j, w in enumerate(p))
    caps_html.append(f'<div id="cap{k}" class="cap clip" data-start="{t0:.3f}" data-duration="{t1-t0:.3f}" data-track-index="9"><span>{spans.strip()}</span></div>')
    caps_js.append(f'tl.fromTo("#cap{k} span", {{ scale: 0.78, y: 14 }}, {{ scale: 1, y: 0, duration: 0.16, ease: "back.out(2.6)" }}, {t0:.3f});')
    for j, w in enumerate(p):
        caps_js.append(f'tl.set("#c{k}w{j}", {{ color: "#ffd23f" }}, {w["t0"]:.3f});')
        if j: caps_js.append(f'tl.set("#c{k}w{j-1}", {{ color: "#ffffff" }}, {w["t0"]:.3f});')

# ---------------- fondos y piezas ----------------
def brillo(id_):  # fondo de teletienda: brillo morado/azul con destellos (como el bodegón de las latas del viral)
    import random
    rnd = random.Random(id_)
    est = "".join(f'<circle class="est" cx="{rnd.randint(30,1050)}" cy="{rnd.randint(80,1850)}" r="{rnd.choice((3,4,5,7))}" fill="#fff" opacity="{rnd.choice((0.5,0.8,1))}"/>' for _ in range(46))
    return f'''<rect width="1080" height="1920" fill="url(#gbrillo)"/>
      <g id="{id_}rayos" opacity="0.22">{''.join(f'<path d="M540 900 L{540+1400*__import__("math").cos(a/9*3.1416):.0f} {900+1400*__import__("math").sin(a/9*3.1416):.0f} L{540+1400*__import__("math").cos((a+0.5)/9*3.1416):.0f} {900+1400*__import__("math").sin((a+0.5)/9*3.1416):.0f} Z" fill="#9fb4ff"/>' for a in range(0, 18, 2))}</g>
      <g id="{id_}est">{est}</g>'''

def anillos(id_, x, y):
    return f'<g id="{id_}" transform="translate({x} {y})" fill="none" stroke="#ffd23f" stroke-width="10" stroke-linecap="round"><path d="M-140 -60 Q-170 0 -140 60"/><path d="M-185 -95 Q-230 0 -185 95"/><path d="M140 -60 Q170 0 140 60"/><path d="M185 -95 Q230 0 185 95"/></g>'

def rayo(x, y, sc=1.0, rot=0):
    return f'<path transform="translate({x} {y}) rotate({rot}) scale({sc})" d="M0 -90 L-40 10 L-5 10 L-25 95 L45 -15 L8 -15 L30 -90 Z" fill="#ffe14a" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'

cuadro = f'''<g class="mano"><rect width="1080" height="1920" fill="#cfc8bb"/>
      {''.join(f'<path d="M0 {y} L1080 {y}" stroke="#bfb7a8" stroke-width="4"/>' for y in range(200, 1920, 160))}
      <rect x="150" y="260" width="780" height="900" rx="18" fill="#9aa3ab" stroke="{INK}" stroke-width="10"/>
      <rect x="190" y="300" width="700" height="820" rx="10" fill="#e9ecef" stroke="{INK}" stroke-width="6"/>
      {''.join(f'<rect x="{230+c*80}" y="{350+r*250}" width="60" height="150" rx="8" fill="#fff" stroke="{INK}" stroke-width="6"/><rect x="{245+c*80}" y="{375+r*250+(0 if (r+c)%3 else 60)}" width="30" height="50" rx="5" fill="{"#e23b3b" if (r+c)%4==1 else "#2e9e57"}"/>' for r in range(3) for c in range(8))}
      <path d="M250 1160 Q230 1400 120 1500 M420 1160 Q450 1350 380 1520 M660 1160 Q620 1420 760 1560 M820 1160 Q900 1300 980 1420" fill="none" stroke="#e23b3b" stroke-width="14"/>
      <path d="M300 1160 Q300 1380 200 1600 M560 1160 Q540 1400 580 1650" fill="none" stroke="#2c3e8f" stroke-width="14"/></g>
      <g transform="translate(240 1130)"><g id="toni1">{toni("t1", brazos="cruzados")}</g></g>
      <g id="pelo1" class="mano">{''.join(f'<path d="M{540+dx} 1285 L{540+dx*1.6:.0f} {1190-abs(dx)*0.2:.0f}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>' for dx in (-90,-55,-20,20,55,90))}</g>
      <g id="chispas1">{rayo(170, 900, 1.0, -20)}{rayo(900, 860, 1.2, 15)}{rayo(860, 1520, 0.9, 30)}{rayo(200, 1560, 0.8, -35)}</g>
      <g transform="translate(830 1720) rotate(14) scale(0.5)"><g id="bolsillo1">{movil}</g></g>{anillos("an1", 830, 1720)}
      <rect id="flash1" width="1080" height="1920" fill="#fff" opacity="0"/>'''

hueco = f'''<g class="mano"><rect width="1080" height="1920" fill="#1c1d24"/>
      <rect x="180" y="0" width="720" height="1920" fill="#2a2c36" stroke="#000" stroke-width="10"/>
      <path d="M260 0 L260 1920 M820 0 L820 1920" stroke="#6b6f7c" stroke-width="18"/>
      {''.join(f'<path d="M260 {y} L820 {y}" stroke="#3b3e4a" stroke-width="8"/>' for y in range(120, 1920, 300))}
      <path d="M470 0 L470 1920 M610 0 L610 1920" stroke="#8a8f99" stroke-width="7"/>
      <rect x="180" y="0" width="720" height="210" fill="#e9e3d8" stroke="{INK}" stroke-width="10"/><text x="540" y="140" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="90" fill="{INK}">PLANTA 4</text></g>
      <g id="mov2"><g transform="translate(540 420) scale(0.9)">{movil}</g></g>
      <g id="mano2" class="mano"><path d="M180 260 Q330 300 420 330" stroke="#1d1a19" stroke-width="70" stroke-linecap="round" fill="none"/><ellipse cx="440" cy="335" rx="52" ry="40" fill="#e2b48f" stroke="{INK}" stroke-width="7"/></g>
      <g transform="translate(0 230)"><g id="noo2"><path d="M560 250 L960 250 Q990 250 990 280 L990 400 Q990 430 960 430 L640 430 L590 490 L610 430 L560 430 Q530 430 530 400 L530 280 Q530 250 560 250 Z" fill="#fff" stroke="{INK}" stroke-width="7"/>
      <text x="760" y="372" text-anchor="middle" font-family="Archivo Black" font-size="80" fill="#e23b3b">¡NOOO!</text></g></g>'''

ascensor = f'''<g class="mano"><rect width="1080" height="1920" fill="#7d868f"/>
      <rect x="110" y="200" width="860" height="1560" rx="10" fill="#b8c0c7" stroke="{INK}" stroke-width="10"/>
      {''.join(f'<path d="M{x} 200 L{x} 1760" stroke="#a3abb3" stroke-width="5"/>' for x in range(200, 970, 90))}
      <rect x="380" y="240" width="320" height="120" rx="12" fill="#101418" stroke="{INK}" stroke-width="7"/>
      <text id="planta3" x="540" y="330" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="90" fill="#e23b3b">-3</text></g>
      <g transform="translate(240 600)"><g id="toni3">{toni("t3", brazos="barbilla")}</g></g>
      <g id="mov3" transform="translate(760 1390) rotate(-8) scale(0.5)">{movil_perdida}</g>
      <g class="mano"><rect id="pl3" x="110" y="200" width="430" height="1560" fill="#9aa2a9" stroke="{INK}" stroke-width="9"/><rect id="pr3" x="540" y="200" width="430" height="1560" fill="#9aa2a9" stroke="{INK}" stroke-width="9"/></g>
      <g id="ayuda3"><rect x="300" y="460" width="480" height="120" rx="20" fill="#ffd23f" stroke="{INK}" stroke-width="7" transform="rotate(-6 540 520)"/>
      <text x="540" y="550" text-anchor="middle" font-family="Archivo Black" font-size="78" fill="{INK}" transform="rotate(-6 540 520)">¡AYUDA!</text></g>
      <rect id="osc3" width="1080" height="1920" fill="#000" opacity="0"/>'''

YS = (480, 640, 800, 960, 1300, 1460)
chats = ["Cliente urgente", "Señora del 3.º B", "Presupuesto cocina", "Comunidad Los Pinos", "Número desconocido", "Tu madre"]
wasap = f'''<g class="mano"><rect width="1080" height="1920" fill="#e9e3d8"/>
      <rect x="150" y="150" width="780" height="1600" rx="80" fill="{INK}"/><rect x="180" y="190" width="720" height="1520" rx="56" fill="#fff"/>
      <rect x="180" y="190" width="720" height="190" rx="56" fill="#128c4a"/><rect x="180" y="300" width="720" height="80" fill="#128c4a"/>
      <text x="230" y="320" font-family="Inter" font-weight="900" font-size="58" fill="#fff">WhatsApp</text></g>
      {''.join(f'<g id="ch4_{i}"><circle cx="270" cy="{YS[i]}" r="56" fill="#cfd8dc" stroke="{INK}" stroke-width="5"/><text x="350" y="{YS[i]-10}" font-family="Inter" font-weight="800" font-size="40" fill="{INK}">{c}</text><text x="350" y="{YS[i]+35}" font-family="Inter" font-weight="600" font-size="30" fill="#777">¿Me puedes llamar?</text><circle cx="835" cy="{YS[i]+10}" r="32" fill="#25d366"/><text x="835" y="{YS[i]+23}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#fff">{(9,7,12,5,3,11)[i]}</text></g>' for i, c in enumerate(chats))}
      <g id="b47"><circle cx="820" cy="250" r="120" fill="#e23b3b" stroke="{INK}" stroke-width="9"/><text x="820" y="292" text-anchor="middle" font-family="Archivo Black" font-size="118" fill="#fff">47</text></g>'''

noche = f'''<g class="mano"><rect width="1080" height="1920" fill="#141a33"/>
      <rect x="120" y="230" width="520" height="560" fill="#0b1026" stroke="#000" stroke-width="12"/>
      <path d="M380 230 L380 790 M120 510 L640 510" stroke="#000" stroke-width="12"/>
      <circle id="luna5" cx="520" cy="360" r="70" fill="#f4e7a1"/><circle cx="548" cy="340" r="62" fill="#0b1026"/>
      {''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x, y in ((180,300),(300,420),(470,600),(220,690),(590,700),(330,300)))}
      <circle cx="840" cy="420" r="120" fill="#f0eee6" stroke="#000" stroke-width="10"/><circle cx="840" cy="420" r="8" fill="#000"/>
      <path id="aguja5" d="M840 420 L840 330" stroke="#000" stroke-width="10" stroke-linecap="round"/><path id="aguja5b" d="M840 420 L900 420" stroke="#000" stroke-width="14" stroke-linecap="round"/>
      <rect y="1480" width="1080" height="440" fill="#2a2140"/></g>
      <path d="M540 1480 L180 1180 L900 1180 Z" fill="#7fd0ff" opacity="0.18"/>
      <g transform="translate(240 1080)"><g id="toni5" style="filter: brightness(0.62)">{toni("t5", brazos="cruzados")}</g></g>
      <g transform="translate(540 1720) scale(0.55)">{movil}</g>
      <g id="z5"><text x="760" y="900" font-family="Archivo Black" font-size="90" fill="#9fb4ff">Z</text><text x="840" y="820" font-family="Archivo Black" font-size="70" fill="#9fb4ff">z</text></g>'''

def cliente(id_):
    return f'''<g id="{id_}" class="mano">
      <path d="M40 760 Q40 470 300 440 Q560 470 560 760 Z" fill="#c2577a" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="300" cy="290" rx="105" ry="118" fill="#f0c9a5" stroke="{INK}" stroke-width="8"/>
      <path d="M190 270 Q180 150 300 150 Q430 150 412 280 Q400 200 300 200 Q215 205 190 270 Z" fill="#6b3b22" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="262" cy="290" rx="10" ry="12" fill="{INK}"/><ellipse cx="338" cy="290" rx="10" ry="12" fill="{INK}"/>
      <path d="M262 345 Q300 370 338 345" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      <rect x="395" y="230" width="62" height="120" rx="12" fill="{INK}"/></g>'''
cunado = toni("t6b", brazos="cruzados").replace("#e8692e", "#2c7be5").replace(
    '<path d="M268 340 L332 338"', '<path d="M240 322 Q300 300 360 322 Q330 340 300 330 Q270 340 240 322 Z" fill="#3a2414"/><path d="M262 352 Q300 380 338 352"')
otro = f'''<g class="mano"><rect width="1080" height="1920" fill="#f3d9a4"/><rect y="1350" width="1080" height="570" fill="#e0bf7e"/>
      <rect x="0" y="960" width="1080" height="12" fill="{INK}"/></g>
      <g transform="translate(-40 560) scale(0.85)">{cliente("cli6")}</g>
      <g transform="translate(540 560) scale(0.85)"><g id="cu6">{cunado}</g></g>
      <g id="cart6"><rect x="560" y="330" width="460" height="130" rx="14" fill="#2c7be5" stroke="{INK}" stroke-width="7"/>
      <text x="790" y="383" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="#fff">OTRO ELECTRICISTA</text>
      <text x="790" y="438" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#ffd23f">¡LO COJO A LA PRIMERA!</text></g>
      <g transform="translate(540 1500) rotate(-10)"><g id="sello6"><rect x="-300" y="-95" width="600" height="190" rx="18" fill="none" stroke="#d8141c" stroke-width="14"/>
      <text x="0" y="40" text-anchor="middle" font-family="Archivo Black" font-size="104" fill="#d8141c">TU CUÑADO</text></g></g>'''

ruina = f'''<g class="mano"><rect width="1080" height="1920" fill="#d8d2c6"/><rect y="1400" width="1080" height="520" fill="#a39b8d"/>
      {''.join(f'<path d="M{x} 1400 Q{x+60} {1250+(x%3)*40} {x+150} 1420" fill="none" stroke="{INK}" stroke-width="10"/>' for x in (60, 330, 620, 850))}</g>
      <g transform="translate(240 860)"><g id="toni7">{toni("t7", brazos="manos")}</g></g>
      <g transform="translate(160 1620) rotate(-30) scale(0.45)">{movil_perdida}</g><g transform="translate(900 1650) rotate(40) scale(0.4)">{movil_perdida}</g>'''

jefa_brillo = f'''{brillo("b8")}
      <g id="pd8"><ellipse cx="540" cy="1480" rx="330" ry="60" fill="#000" opacity="0.35"/></g>
      <g transform="translate(240 640)"><g id="jefa8">{jefa("j8")}</g></g>'''

def montes():
    return f'''<g class="mano"><rect width="1080" height="1920" fill="url(#gnoche)"/>
      {''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" opacity="0.8"/>' for x, y in ((80,140),(260,90),(420,190),(640,120),(800,210),(990,100),(150,330),(900,360)))}
      <path d="M0 900 L180 560 L330 760 L520 420 L720 780 L860 600 L1080 880 L1080 1920 L0 1920 Z" fill="#26335c" stroke="#0e142b" stroke-width="8"/>
      <path d="M470 520 L520 420 L575 520 L540 505 L510 530 Z M140 640 L180 560 L215 625 Z M830 650 L860 600 L895 655 Z" fill="#dfe8ff"/>
      <path d="M0 1150 L140 1000 L260 1120 L420 960 L600 1140 L760 1000 L1080 1180 L1080 1920 L0 1920 Z" fill="#1a2445"/>
      {''.join(f'<path d="M{x} {y} L{x-40} {y+120} L{x+40} {y+120} Z" fill="#0f1730"/>' for x, y in ((90,1080),(200,1110),(880,1100),(990,1130),(780,1120)))}
      <path d="M0 1560 Q300 1500 540 1580 Q800 1650 1080 1560 L1080 1920 L0 1920 Z" fill="#3c5a8f" opacity="0.9"/>
      <path d="M80 1620 q60 -20 120 0 M500 1650 q60 -20 120 0 M800 1630 q60 -20 120 0" fill="none" stroke="#cfe0ff" stroke-width="6"/></g>'''
final = f'''{montes()}
      <g transform="translate(40 1000) scale(0.82)"><g id="toni9">{toni("t9", brazos="cruzados")}</g></g>
      <g transform="translate(560 940) scale(0.72)"><g id="jefa9">{jefa("j9")}</g></g>'''

hook = '<div class="pregunta" id="preg0">¿Alguna vez has intentado coger <em>TODAS</em> las llamadas tú solo?</div>'
mejor = '<div id="grande7">¡Tiene que haber una <em>forma mejor!</em></div>'
lahay = '<div id="grande8">La <em>hay.</em></div><div class="marca8"><img src="assets/logo.svg" alt="" />norte.local</div>'
pegs = ''.join(f'<div class="peg" id="pg{i}">{t}</div>' for i, t in enumerate(["LLAMADAS ✓", "WHATSAPP ✓", "CITAS ✓", "24 H ✓"]))
eslogan = '<div id="eslogan"><span id="es1">TRABAJOS PELIGROSOS.</span><span id="es2">CLIENTES ATENDIDOS.</span></div>'
fin = '<div class="pregunta abajo" id="preg9">Comenta <em>RECEPCIÓN</em></div><div id="marca"><img src="assets/logo.svg" alt="" />norte.local</div>'

def lienzo(e, inner): return f'<svg data-layout-allow-overflow class="lienzo" viewBox="0 0 1080 1920"><g id="cam{e}">{inner}</g></svg>'
E = {}
E[0] = clip(0, lienzo(0, f'''{brillo("b0")}<g transform="translate(240 760)"><g id="toni0">{toni("t0", brazos="cruzados")}</g></g>
      <g transform="translate(840 1260) rotate(10) scale(0.6)"><g id="mov0">{movil}</g></g>{anillos("an0", 840, 1260)}''') + hook)
E[1] = clip(1, lienzo(1, cuadro) + '<div class="intento">1. EL CUADRO ELÉCTRICO</div>')
E[2] = clip(2, lienzo(2, hueco) + '<div class="intento">2. EL HUECO DEL ASCENSOR</div>')
E[3] = clip(3, lienzo(3, ascensor) + '<div class="intento">3. ENCERRADO</div>')
E[4] = clip(4, lienzo(4, wasap) + '<div class="intento">4. LOS WHATSAPPS</div>')
E[5] = clip(5, lienzo(5, noche) + '<div class="intento">5. LA NOCHE</div>')
E[6] = clip(6, lienzo(6, otro) + '<div class="intento">6. EL CLIENTE</div>')
E[7] = clip(7, lienzo(7, ruina) + mejor, "bn")
E[8] = clip(8, lienzo(8, jefa_brillo) + lahay + pegs)
E[9] = clip(9, lienzo(9, final) + eslogan + fin)

# ---------------- tiempos clave ----------------
s = {e: SC[e][0] for e in range(NE)}
t_todas = tw("todas", tr=0); t_suena = tw("suena"); t_cuadro = tw("cuadro"); t_cae = tw("cae"); t_hueco = tw("hueco")
t_bajas = tw("bajas"); t_encer = tw("encerrado"); t_resc = tw("rescatan"); t_cuar = tw("cuarenta"); t_uno = tw("uno", tr=5)
t_noche = tw("noche"); t_otro = tw("otro", tr=6); t_cun = tw("cuñado"); t_mejor = tw("mejor"); t_hay = tw("hay", tr=9)
t_rec = tw("recepcionista", tr=10); t_coge = tw("Coge", tr=11); t_cont = tw("contesta", tr=11); t_agen = tw("agenda", tr=11)
t_24 = tw("veinticuatro"); t_trab = tw("Trabajos"); t_cli = tw("Clientes", tr=12); t_coment = tw("Comenta")

sfx = []
def fx(nombre, t, vol=0.6, dur=1.0):
    sfx.append(f'<audio id="fx{len(sfx)}" class="clip" src="assets/{nombre}" data-start="{max(0,t):.3f}" data-duration="{dur}" data-volume="{vol}" data-track-index="{12+len(sfx)}"></audio>')
fx("ring.wav", 0.0, 0.25, 1.6); fx("sparkle.mp3", 0.1, 0.35, 1.0)
for e in range(1, 7): fx("whoosh.mp3", s[e] - 0.1, 0.4, 0.6)
fx("ring.wav", t_suena, 0.22, 1.2); fx("glitch-1.mp3", t_cuadro, 0.55, 0.8); fx("impact-bass-2.mp3", t_cuadro + 0.1, 0.5, 0.9)
fx("riser.mp3", t_cae - 0.2, 0.3, 1.4); fx("boing.wav", t_hueco + 0.4, 0.45, 0.6)
fx("impact-bass-1.mp3", t_encer, 0.6, 1.0); fx("glitch-1.mp3", t_encer + 0.3, 0.3, 0.5)
fx("notification.mp3", t_resc, 0.35, 0.7); fx("impact-bass-2.mp3", t_cuar, 0.6, 1.0)
for k in range(5): fx("notification.mp3", t_cuar + 0.25 + k * 0.18, 0.25, 0.5)
fx("chime.mp3", t_noche, 0.4, 0.9); fx("pop.mp3", t_otro, 0.45, 0.4); fx("impact-bass-1.mp3", t_cun, 0.7, 1.1); fx("glitch-1.mp3", t_cun, 0.35, 0.6)
fx("whoosh.mp3", s[7] - 0.1, 0.45, 0.6); fx("impact-bass-2.mp3", t_mejor, 0.6, 1.0)
fx("riser.mp3", s[8] - 1.2, 0.35, 1.3); fx("impact-bass-1.mp3", t_hay, 0.8, 1.2); fx("sparkle.mp3", t_hay + 0.1, 0.45, 1.0)
for t in (t_coge, t_cont, t_agen, t_24): fx("pop.mp3", t, 0.5, 0.4)
fx("whoosh.mp3", s[9] - 0.1, 0.45, 0.6); fx("impact-bass-2.mp3", t_trab, 0.5, 0.9); fx("sparkle.mp3", t_cli, 0.4, 1.0); fx("pop.mp3", t_coment, 0.5, 0.4)

js = []
J = js.append
def punch(sel, t, sc=1.12, o="50% 45%", d=0.22):
    J(f'tl.fromTo("{sel}", {{ scale: 1 }}, {{ scale: {sc}, transformOrigin: "{o}", duration: {d}, ease: "back.out(2)" }}, {t:.3f});')
def shake(sel, t, n=5, a=12):
    J(f'tl.fromTo("{sel}", {{ x: 0 }}, {{ x: {a}, duration: 0.04, yoyo: true, repeat: {n}, ease: "none" }}, {t:.3f});')
def titila(sel, t0, dur):
    J(f'tl.fromTo("{sel} .est", {{ opacity: 0.2 }}, {{ opacity: 1, duration: 0.3, yoyo: true, repeat: {max(1, int(dur/0.3)) | 1}, stagger: {{ each: 0.04, from: "random" }}, ease: "sine.inOut" }}, {t0:.3f});')
def vibra(sel, t0, dur):
    J(f'tl.fromTo("{sel}", {{ rotation: -6 }}, {{ rotation: 6, transformOrigin: "50% 50%", duration: 0.06, yoyo: true, repeat: {max(1, int(dur/0.06)) | 1}, ease: "none" }}, {t0:.3f});')
# 0. Gancho: teletienda morada, Toni y el móvil sonando desde el fotograma 0
J('tl.fromTo("#cam0", { scale: 1.18, transformOrigin: "50% 55%" }, { scale: 1.02, duration: 1.6, ease: "power2.out" }, 0);')
J(f'tl.to("#b0rayos", {{ rotation: 25, svgOrigin: "540 900", duration: {s[1]:.2f}, ease: "none" }}, 0);'); titila("#b0est", 0, s[1])
vibra("#mov0", 0, s[1]); J(f'tl.fromTo("#an0", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12, yoyo: true, repeat: {int(s[1]/0.12) | 1} }}, 0);')
J('tl.fromTo("#preg0", { scale: 0.85, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.2, ease: "back.out(2.4)" }, 0.03);')
J(f'tl.fromTo("#preg0 em", {{ scale: 1 }}, {{ scale: 1.25, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }}, {t_todas:.3f});')
J(f'tl.to("#toni0", {{ y: -14, duration: 0.25, yoyo: true, repeat: 9, ease: "sine.inOut" }}, 0);')
# 1-6: cada desgracia entra con su rótulo numerado y un empujón de cámara
for e in range(1, 7):
    J(f'tl.fromTo("#s{e} .intento", {{ x: -1100 }}, {{ x: 0, duration: 0.25, ease: "power3.out" }}, {s[e]+0.05:.3f});')
    J(f'tl.fromTo("#cam{e}", {{ scale: 1.14, transformOrigin: "50% 50%" }}, {{ scale: 1.0, duration: {SC[e][1]-s[e]:.2f}, ease: "power1.out" }}, {s[e]:.3f});')
vibra("#bolsillo1", s[1], t_cuadro - s[1] + 0.5)
J(f'tl.fromTo("#chispas1", {{ opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.12, ease: "power4.out" }}, {t_cuadro:.3f});')
J(f'tl.fromTo("#pelo1", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.05 }}, {t_cuadro:.3f});')
J(f'tl.set("#flash1", {{ opacity: 0.9 }}, {t_cuadro:.3f}); tl.to("#flash1", {{ opacity: 0, duration: 0.25 }}, {t_cuadro:.3f}); tl.set("#flash1", {{ opacity: 0.7 }}, {t_cuadro+0.35:.3f}); tl.to("#flash1", {{ opacity: 0, duration: 0.2 }}, {t_cuadro+0.35:.3f});')
shake("#cam1", t_cuadro, 9, 16)
J(f'tl.fromTo("#mov2", {{ y: 0, rotation: 0 }}, {{ y: 1500, rotation: 540, svgOrigin: "540 420", duration: 1.5, ease: "power2.in" }}, {t_cae:.3f});')
J(f'tl.fromTo("#noo2", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)" }}, {t_cae+0.25:.3f});')
J(f'tl.fromTo("#pl3", {{ x: -440 }}, {{ x: -130, duration: 0.35, ease: "power2.in" }}, {t_encer:.3f}); tl.fromTo("#pr3", {{ x: 440 }}, {{ x: 130, duration: 0.35, ease: "power2.in" }}, {t_encer:.3f});')
shake("#cam3", t_encer + 0.35, 7, 14)
J(f'tl.fromTo("#ayuda3", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)" }}, {t_encer+0.45:.3f});')
J(f'tl.fromTo("#osc3", {{ opacity: 0 }}, {{ opacity: 0.55, duration: 0.05, yoyo: true, repeat: 5 }}, {t_encer+0.7:.3f});')
J(f'tl.fromTo("#b47", {{ scale: 0, svgOrigin: "820 250" }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {t_cuar:.3f});')
J(f'tl.to("#b47", {{ scale: 1.15, svgOrigin: "820 250", duration: 0.15, yoyo: true, repeat: 5 }}, {t_cuar+0.35:.3f});')
for i in range(6): J(f'tl.fromTo("#ch4_{i}", {{ x: 700, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.2, ease: "power3.out" }}, {s[4]+0.1+i*0.12:.3f});')
J(f'tl.fromTo("#aguja5", {{ rotation: 0 }}, {{ rotation: 1440, svgOrigin: "840 420", duration: {SC[5][1]-s[5]:.2f}, ease: "power1.in" }}, {s[5]:.3f});')
J(f'tl.fromTo("#aguja5b", {{ rotation: 0 }}, {{ rotation: 120, svgOrigin: "840 420", duration: {SC[5][1]-s[5]:.2f}, ease: "power1.in" }}, {s[5]:.3f});')
J(f'tl.fromTo("#z5", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4 }}, {t_noche:.3f});')
J(f'tl.fromTo("#cu6", {{ x: 700 }}, {{ x: 0, duration: 0.3, ease: "back.out(1.6)" }}, {t_otro-0.1:.3f});')
J(f'tl.fromTo("#cart6", {{ y: -500 }}, {{ y: 0, duration: 0.3, ease: "back.out(2)" }}, {t_otro+0.1:.3f});')
J(f'tl.fromTo("#sello6", {{ scale: 2.4, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "power4.in" }}, {t_cun:.3f});')
shake("#cam6", t_cun + 0.18, 7, 14)
# 7. ¡Tiene que haber una forma mejor! (en blanco y negro, plano que se acerca)
J(f'tl.fromTo("#cam7", {{ scale: 1.0, transformOrigin: "50% 55%" }}, {{ scale: 1.22, duration: {SC[7][1]-s[7]:.2f}, ease: "power1.in" }}, {s[7]:.3f});')
J(f'tl.fromTo("#grande7", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "power4.out" }}, {s[7]+0.15:.3f});')
J(f'tl.to("#toni7", {{ y: -20, duration: 0.18, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {s[7]:.3f});')
shake("#grande7", t_mejor, 5, 10)
# 8. La hay: vuelve el color, la jefa aparece en el brillo de teletienda
J(f'tl.to("#b8rayos", {{ rotation: 30, svgOrigin: "540 900", duration: {SC[8][1]-s[8]:.2f}, ease: "none" }}, {s[8]:.3f});'); titila("#b8est", s[8], SC[8][1]-s[8])
J(f'tl.fromTo("#jefa8", {{ scale: 0, transformOrigin: "50% 80%" }}, {{ scale: 1, duration: 0.4, ease: "back.out(2)" }}, {t_hay-0.05:.3f});')
J(f'tl.fromTo("#grande8", {{ scale: 1.8, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: "power4.out" }}, {t_hay-0.05:.3f});')
J(f'tl.to("#grande8", {{ opacity: 0, y: -60, duration: 0.25 }}, {t_rec-0.1:.3f});')
J(f'tl.fromTo("#s8 .marca8", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {t_rec:.3f});')
J(f'tl.to("#jefa8", {{ y: -16, duration: 0.3, yoyo: true, repeat: 15, ease: "sine.inOut" }}, {t_hay+0.4:.3f});')
for i, t in enumerate((t_coge, t_cont, t_agen, t_24)):
    J(f'tl.fromTo("#pg{i}", {{ scale: 0, rotation: {(-1)**i*25} }}, {{ scale: 1, rotation: {(-1)**i*-5}, duration: 0.3, ease: "back.out(3)" }}, {t - 0.05:.3f});')
# 9. Eslogan doble y CTA sobre el paisaje nocturno
J(f'tl.fromTo("#cam9", {{ scale: 1.12, transformOrigin: "50% 40%" }}, {{ scale: 1.0, duration: {T-s[9]:.2f}, ease: "power1.out" }}, {s[9]:.3f});')
J(f'tl.fromTo("#es1", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25, ease: "power3.out" }}, {t_trab-0.05:.3f});')
J(f'tl.fromTo("#es2", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25, ease: "power3.out" }}, {t_cli-0.05:.3f});')
J(f'tl.fromTo("#preg9", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {t_coment-0.05:.3f});')
J(f'tl.fromTo("#marca", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {t_coment + 0.4:.3f});')
J(f'tl.to("#jefa9", {{ y: -12, duration: 0.3, yoyo: true, repeat: 13, ease: "sine.inOut" }}, {s[9]:.3f});')
J(f'tl.to("#grano", {{ backgroundPosition: "137px 91px", duration: 0.08, repeat: {int(T/0.08)}, ease: "steps(1)" }}, 0);')

html = f'''<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --tinta: {INK}; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #120b3a; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Inter"; }}
      .esc {{ position: absolute; inset: 0; overflow: hidden; }}
      .esc.bn {{ filter: grayscale(1) contrast(1.25); }}
      svg.lienzo {{ position: absolute; inset: 0; width: 1080px; height: 1920px; }}
      .mano {{ filter: url(#lapiz); }}
      .cap {{ position: absolute; left: 0; right: 0; top: 1115px; display: flex; justify-content: center; z-index: 5; }}
      .cap span {{ display: inline-block; background: var(--tinta); color: #fff; font-family: "Oswald"; font-weight: 700; font-size: 76px; letter-spacing: 1px; padding: 4px 28px 12px; border-radius: 18px; transform-origin: 50% 60%; }}
      .cap b {{ font-weight: 700; }}
      .pregunta {{ position: absolute; top: 260px; left: 70px; right: 70px; text-align: center; font-family: "Oswald"; font-weight: 700; font-size: 82px; line-height: 1.04; color: #fff; text-shadow: 0 6px 0 var(--tinta), 0 0 24px rgba(0,0,0,.35); -webkit-text-stroke: 3px var(--tinta); z-index: 4; }}
      .pregunta.abajo {{ top: 640px; font-size: 100px; }}
      .pregunta em {{ font-style: normal; color: #ffd23f; display: inline-block; }}
      .intento {{ position: absolute; top: 250px; left: 80px; background: #ffd23f; color: var(--tinta); font-family: "Oswald"; font-weight: 700; font-size: 52px; padding: 2px 24px 6px; border: 5px solid var(--tinta); border-radius: 12px; z-index: 4; }}
      #grande7, #grande8 {{ position: absolute; top: 300px; left: 50px; right: 50px; text-align: center; font-family: "Oswald"; font-weight: 700; font-size: 130px; line-height: 1.0; color: #fff; -webkit-text-stroke: 5px var(--tinta); text-shadow: 0 10px 0 var(--tinta); z-index: 4; }}
      #grande8 {{ font-size: 190px; top: 250px; }}
      #grande7 em, #grande8 em {{ font-style: normal; color: #ffd23f; display: inline-block; }}
      .marca8 {{ position: absolute; top: 330px; left: 0; right: 0; display: flex; align-items: center; justify-content: center; gap: 18px; font-weight: 900; font-size: 78px; color: #fff; z-index: 4; }}
      .marca8 img {{ width: 100px; height: 100px; }}
      .peg {{ position: absolute; background: #2e9e57; color: #fff; font-family: "Oswald"; font-weight: 700; font-size: 60px; padding: 6px 26px; border: 6px solid var(--tinta); border-radius: 16px; z-index: 6; }}
      #pg0 {{ top: 600px; left: 90px; }} #pg1 {{ top: 780px; right: 90px; background: #128c4a; }} #pg2 {{ top: 1290px; left: 90px; background: #2c3e8f; }} #pg3 {{ top: 1410px; right: 90px; background: #e8692e; }}
      #eslogan {{ position: absolute; top: 330px; left: 40px; right: 40px; display: flex; flex-direction: column; align-items: center; font-family: "Archivo Black"; font-size: 70px; line-height: 1.12; text-align: center; white-space: nowrap; color: #fff; text-shadow: 0 6px 0 rgba(0,0,0,.45); z-index: 4; }}
      #es2 {{ color: #f2b630; }}
      #marca {{ position: absolute; top: 790px; left: 0; right: 0; display: flex; align-items: center; justify-content: center; gap: 18px; font-weight: 900; font-size: 60px; color: #fff; z-index: 4; }}
      #marca img {{ width: 84px; height: 84px; }}
      #grano {{ position: absolute; inset: -40px; pointer-events: none; z-index: 20; opacity: 0.08; mix-blend-mode: multiply; background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>"); }}
      #vineta {{ position: absolute; inset: 0; pointer-events: none; z-index: 19; background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 60%, rgba(0,0,0,.25) 100%); }}
    </style>
  </head>
  <body>
    <svg width="0" height="0" style="position:absolute"><defs>
      <filter id="lapiz" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="r"/><feDisplacementMap in="SourceGraphic" in2="r" scale="5"/></filter>
      <radialGradient id="gbrillo" cx="0.5" cy="0.47" r="0.75"><stop offset="0" stop-color="#7b5cff"/><stop offset="0.45" stop-color="#3a1f9e"/><stop offset="1" stop-color="#0d0838"/></radialGradient>
      <linearGradient id="gnoche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1230"/><stop offset="1" stop-color="#2b3f74"/></linearGradient>
    </defs></svg>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
      {chr(10).join(E[e] for e in range(NE))}
      {chr(10).join(caps_html)}
      <div id="vineta"></div><div id="grano"></div>
      <audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-duration="{T}" data-volume="1" data-track-index="10"></audio>
      <audio id="musica" class="clip" src="assets/musica.mp3" data-start="0" data-duration="{T}" data-media-start="0" data-volume="0.2" data-fade-out="1" data-track-index="11"></audio>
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
