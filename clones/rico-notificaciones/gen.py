"""Clon (02-dic) del viral de @ricoanimations0 «When it starts breathing with you 😃»
(https://www.tiktok.com/@ricoanimations0/video/7693563157494762772 · 3,8 M vistas, 9x su mediana).
Original: gag mudo de 12,7 s, fondo crema, dibujo a línea, rótulo fijo arriba a mano («when it starts breathing with you»),
5 planos (dos personajes → plano general de la clase → primer plano del alumno hinchándose 4,5 s con ojos rojos y sudor →
levanta la mano y el profe le da paso → explota encima del profe). Sin voz salvo un remate.
Aquí (Paco ep. 7): «cuando no has podido mirar el móvil en toda la mañana» → Paco debajo del fregadero con el móvil
vibrando → la pantalla se llena de avisos → primer plano de Paco hinchándose (le salen bocadillos verdes por los
mofletes) → el cliente se asoma: «¿Has visto mi WhatsApp?» → Paco explota en una lluvia de mensajes encima del cliente →
la jefa (recepcionista con IA): «Tranquilo, Paco. Ya los contesto yo.» + pegatinas + COMENTA RECEPCIÓN.
Mismo estilo (crema, línea negra, rótulo a mano fijo), mismos tiempos de plano, mudo salvo el remate. Dibujo y voz propios.
Uso: python3 gen.py carpeta   (carpeta/p con assets; escribe voz.wav y p/index.html)"""
import os, sys, subprocess, wave, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dibujos import *  # noqa

BASE = sys.argv[1] if len(sys.argv) > 1 else "/tmp/rico"
CREMA = "#f8f4e3"; ROJO = "#e0262b"; WA = "#dcf8c6"
L = f'fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"'

# ---------- voz del remate (jefa, Piper sharvard F) ----------
V = os.path.expanduser("~/voces/es_ES-sharvard-medium.onnx"); SR = 22050
LINEAS = [("Tranquilo, Paco. Ya los contesto yo.", 0.0), ("Comenta recepción.", 0.35)]
T_CTA = 12.8
aud = []; tiempos = []; t = T_CTA + 0.35
for txt, pausa in LINEAS:
    p = f"{BASE}/l.wav"
    subprocess.run([sys.executable, "-m", "piper", "-m", V, "-s", "1", "--length-scale", "0.9", "-f", p], input=txt.encode(), check=True, capture_output=True)
    with wave.open(p) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    nz = np.where(np.abs(a) > 300)[0]; a = a[max(0, nz[0] - 200): nz[-1] + 600]
    t += pausa; tiempos.append((t, t + len(a) / SR)); aud.append((t, a)); t += len(a) / SR
T = round(max(t + 1.6, 17.0), 2)
full = np.zeros(int(T * SR) + 10, np.float32)
for t0, a in aud: full[int(t0 * SR): int(t0 * SR) + len(a)] += a
with wave.open(f"{BASE}/p/assets/voz.wav", "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(full.clip(-32768, 32767).astype(np.int16).tobytes())

# ---------- dibujos nuevos ----------
def movil(id_, x, y, s=1.0, badge="3"):
    return (f'<g id="{id_}" transform="translate({x} {y}) scale({s})">'
            f'<rect x="-70" y="-130" width="140" height="260" rx="24" fill="{K}"/><rect x="-56" y="-108" width="112" height="210" rx="10" fill="#9fd3ff"/>'
            f'<g id="{id_}b"><circle cx="66" cy="-128" r="44" fill="{ROJO}" stroke="{K}" stroke-width="8"/>'
            f'<text id="{id_}n" x="66" y="-108" text-anchor="middle" font-family="Bangers" font-size="58" fill="#fff">{badge}</text></g></g>')

def aviso(id_, x, y, txt, icono="💬", w=820):
    return (f'<g id="{id_}"><rect x="{x}" y="{y}" width="{w}" height="150" rx="34" fill="#fff" stroke="{K}" stroke-width="10"/>'
            f'<circle cx="{x+85}" cy="{y+75}" r="48" fill="{"#2e9e57" if icono=="💬" else ROJO}" stroke="{K}" stroke-width="8"/>'
            + (f'<path d="M{x+58} {y+52} h54 a12 12 0 0 1 12 12 v26 a12 12 0 0 1 -12 12 h-30 l-18 16 v-16 h-6 a12 12 0 0 1 -12 -12 v-26 a12 12 0 0 1 12 -12 Z" fill="#fff"/>' if icono == "💬" else f'<path d="M{x+62} {y+60} q8 -10 16 0 l6 14 q2 6 -4 10 q8 18 26 26 q4 -6 10 -4 l14 6 q10 8 0 16 q-12 10 -30 2 q-30 -14 -44 -44 q-8 -18 6 -26 Z" fill="#fff"/>')
            + f'<text x="{x+160}" y="{y+98}" font-family="Comic Neue" font-weight="700" font-size="60" fill="{K}">{txt}</text></g>')

def burbuja(id_, x, y, txt, s=1.0, rot=0, color=WA):
    w = 60 + len(txt) * 33
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<rect x="{-w/2}" y="-58" width="{w}" height="116" rx="40" fill="{color}" stroke="{K}" stroke-width="9"/>'
            f'<path d="M{-w/2+40} 50 L{-w/2+20} 95 L{-w/2+90} 52 Z" fill="{color}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
            f'<text x="0" y="20" text-anchor="middle" font-family="Comic Neue" font-weight="700" font-size="54" fill="{K}">{txt}</text></g></g>')

def paco_hinchado(id_):
    """Primer plano de Paco aguantando: mofletes (#{id_}mf), ojos rojos (#{id_}oj), sudor (#{id_}su)."""
    ojos = "".join(
        f'<ellipse cx="{x}" cy="930" rx="95" ry="105" fill="#ffe1e1" stroke="{K}" stroke-width="11"/>'
        f'<path d="M{x-80} 900 l40 12 l-14 22 M{x+82} 950 l-38 -6 l10 26 M{x-60} 1000 l30 -20 M{x+50} 860 l-20 28" stroke="#e0262b" stroke-width="5" fill="none" stroke-linecap="round"/>'
        f'<circle cx="{x}" cy="935" r="22" fill="{K}"/>' for x in (420, 660))
    suda = "".join(f'<path d="M{x} {y} q-16 30 0 44 q16 -14 0 -44 Z" fill="#7fb7e8" stroke="{K}" stroke-width="5"/>' for x, y in ((270, 820), (810, 860), (300, 1020), (790, 1060), (540, 760)))
    return (f'<g id="{id_}">'
      f'<path d="M260 1920 Q270 1500 540 1440 Q810 1500 820 1920 Z" fill="{AZ}" stroke="{K}" stroke-width="14"/>'
      f'<ellipse cx="540" cy="1010" rx="330" ry="420" fill="{PIEL}" stroke="{K}" stroke-width="14"/>'
      f'<path d="M210 900 Q215 560 540 550 Q865 560 870 900 Z" fill="#e8692e" stroke="{K}" stroke-width="14" stroke-linejoin="round"/>'
      f'<path d="M850 870 Q1000 860 1040 910 Q970 935 850 915 Z" fill="#e8692e" stroke="{K}" stroke-width="12"/>'
      f'<g id="{id_}mf"><circle id="{id_}m1" cx="300" cy="1180" r="120" fill="{PIEL}" stroke="{K}" stroke-width="12"/>'
      f'<circle id="{id_}m2" cx="780" cy="1180" r="120" fill="{PIEL}" stroke="{K}" stroke-width="12"/>'
      f'<path d="M260 1170 q20 -16 40 0 M760 1170 q20 -16 40 0" stroke="#e89a9a" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
      f'<g id="{id_}oj">{ojos}</g>'
      f'<path d="M330 800 Q420 760 500 800 M580 800 Q660 760 750 800" {L} stroke-width="12"/>'
      f'<path d="M520 1010 q20 40 40 0" {L} stroke-width="10"/>'
      f'<path d="M400 1120 Q470 1080 540 1110 Q610 1080 680 1120 Q650 1160 540 1140 Q430 1160 400 1120 Z" fill="#6b4a33" stroke="{K}" stroke-width="8"/>'
      f'<path d="M440 1240 q25 -20 50 0 q25 20 50 0 q25 -20 50 0 q25 20 50 0" {L} stroke-width="10"/>'
      f'<g id="{id_}su" opacity="0">{suda}</g></g>')

def paco_explota(id_):
    """Paco de perfil a la izquierda, boca abierta de par en par."""
    return (f'<g id="{id_}">'
      f'<path d="M-40 1920 Q-20 1450 240 1400 Q470 1450 480 1920 Z" fill="{AZ}" stroke="{K}" stroke-width="14"/>'
      f'<ellipse cx="230" cy="1080" rx="230" ry="290" fill="{PIEL}" stroke="{K}" stroke-width="14"/>'
      f'<path d="M0 1000 Q10 760 230 750 Q450 760 460 1000 Z" fill="#e8692e" stroke="{K}" stroke-width="14" stroke-linejoin="round"/>'
      f'<path d="M440 980 Q560 975 600 1010 Q540 1035 440 1015 Z" fill="#e8692e" stroke="{K}" stroke-width="12"/>'
      f'<path d="M210 1060 l50 -30 M330 1060 l-50 -30" {L} stroke-width="10"/>'
      f'<circle cx="235" cy="1085" r="16" fill="{K}"/><circle cx="330" cy="1085" r="16" fill="{K}"/>'
      f'<ellipse cx="330" cy="1240" rx="120" ry="110" fill="{K}"/><ellipse cx="330" cy="1300" rx="70" ry="38" fill="#e0262b"/></g>')

# ---------- planos (tiempos del original: 1,6 / 1,4 / 4,5 / 1,3 / 3,9 s) ----------
CORTES = [0.0, 1.7, 3.1, 7.6, 8.9, T_CTA, T]
def esc_(sv, s, o="540 1000"):
    x, y = o.split(); return f'<g transform="translate({x} {y}) scale({s}) translate(-{x} -{y})">{sv}</g>'

P = []
# A: debajo del fregadero, el móvil vibrando en el suelo
P.append(esc_(cocina("a", piernas=True, movil=False), 0.9, "540 1300") + ring("ar", 930, 1520) + movil("am", 840, 1640, 0.8, "3"))
# B: pantalla del móvil llenándose de avisos
B = (f'<rect x="90" y="380" width="900" height="1480" rx="90" fill="{K}"/><rect x="120" y="440" width="840" height="1380" rx="50" fill="#bfe3ff"/>'
     f'<text x="540" y="600" text-anchor="middle" font-family="Bangers" font-size="120" fill="#fff" stroke="{K}" stroke-width="4">10:47</text>')
avs = [("Llamada perdida (9)", "📞"), ("¿Para cuándo?", "💬"), ("¿Me llamas?", "💬"), ("¡¡URGENTE!!", "💬"), ("Llamada perdida (12)", "📞"), ("¿Hola?", "💬")]
for i, (tx, ic) in enumerate(avs): B += aviso(f"bv{i}", 130, 680 + i * 180, tx, ic)
P.append(B)
# C: primer plano hinchándose (4,5 s) con bocadillos que se le escapan por los mofletes
fug = "".join(burbuja(f"cf{i}", x, y, tx, 0.75, r) for i, (x, y, tx, r) in enumerate(((160, 1450, "¿Hola?", -8), (930, 1420, "¿Y eso?", 8), (150, 1650, "¡Llámame!", -5), (930, 1650, "¿Vienes?", 6))))
P.append(esc_(paco_hinchado("ch"), 1.0) + fug)
# D: el cliente se asoma (con su bocadillo)
P.append(esc_(cliente("dc", "normal"), 0.95, "540 1300") + burbuja("db", 560, 560, "¿Has visto mi WhatsApp?", 1.0, -3, "#fff"))
# E: explota encima del cliente
lluvia = [("¿Para cuándo?", 700, 760, -12), ("¡URGENTE!", 900, 960, 10), ("¿Me llamas?", 720, 1130, 6), ("Llamada perdida", 800, 1310, -8),
          ("¿Presupuesto?", 860, 1490, 12), ("¿Hola?", 640, 1640, -6), ("¿Vienes hoy?", 870, 1760, 8), ("¡¡PACO!!", 760, 580, 4)]
E = f'<g transform="translate(250 380) scale(0.78)">{cliente("ec", "susto")}</g>' + f'<g id="esal">' + "".join(burbuja(f"el{i}", x, y, tx, 0.9, r) for i, (tx, x, y, r) in enumerate(lluvia)) + '</g>' + f'<g transform="translate(-30 240) scale(0.86)">{paco_explota("ep")}</g>'
P.append(E)
# F: la jefa (recepcionista con IA) lo arregla
P.append(f'<g transform="translate(540 1300) scale(0.78) translate(-540 -1100)">{jefa("fj", "sonrie", "abajo")}</g>')

clips, js = [], []; J = js.append
for k, sv in enumerate(P):
    a, b = CORTES[k], CORTES[k + 1]
    extra = ""
    if k == 5:
        extra = '''<div class="pegs"><div id="pg0" class="peg">LLAMADAS ✓</div><div id="pg1" class="peg">WHATSAPP ✓</div><div id="pg2" class="peg">CITAS ✓</div><div id="pg3" class="peg">24 H</div></div>
        <div id="ctabox"><div class="marca"><img src="assets/logo.svg"/>norte.local</div><div class="coment">COMENTA <em>RECEPCIÓN</em></div></div>'''
    clips.append(f'<div id="s{k}" class="esc clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="0"><svg class="lienzo" viewBox="0 0 1080 1920" data-layout-allow-overflow><g id="z{k}">{sv}</g></svg>{extra}</div>')
    J(f'tl.fromTo("#z{k}", {{ scale: 1.0 }}, {{ scale: 1.04, svgOrigin: "540 1000", duration: {b-a:.2f}, ease: "none" }}, {a:.3f});')

def vibra(sel, t0, dur, a=6):
    J(f'tl.fromTo("{sel}", {{ rotation: -{a} }}, {{ rotation: {a}, transformOrigin: "50% 50%", duration: 0.05, yoyo: true, repeat: {max(1, int(dur/0.05)) | 1}, ease: "none" }}, {t0:.3f});')
def shake(sel, t, n=6, a=14):
    J(f'tl.fromTo("{sel}", {{ x: 0 }}, {{ x: {a}, duration: 0.04, yoyo: true, repeat: {n}, ease: "none" }}, {t:.3f});')

# A
vibra("#am", 0.05, 1.6, 8); J('tl.fromTo("#ar", { opacity: 0 }, { opacity: 1, duration: 0.1, yoyo: true, repeat: 15 }, 0);')
# B: avisos que caen uno tras otro
for i in range(len(avs)):
    J(f'tl.fromTo("#bv{i}", {{ y: -120, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.14, ease: "back.out(2)" }}, {1.72 + i*0.2:.3f});')
# C: respira y se hincha cada vez más (mofletes y ojos), suda, se le escapan bocadillos
c0 = CORTES[2]
for n in range(7):
    t = c0 + 0.15 + n * 0.62; s = 1.0 + 0.09 * (n + 1)
    J(f'tl.to("#chm1", {{ scale: {s:.2f}, svgOrigin: "300 1180", duration: 0.3, ease: "power2.out" }}, {t:.3f}); tl.to("#chm1", {{ scale: {s-0.07:.2f}, svgOrigin: "300 1180", duration: 0.3 }}, {t+0.3:.3f});')
    J(f'tl.to("#chm2", {{ scale: {s:.2f}, svgOrigin: "780 1180", duration: 0.3, ease: "power2.out" }}, {t:.3f}); tl.to("#chm2", {{ scale: {s-0.07:.2f}, svgOrigin: "780 1180", duration: 0.3 }}, {t+0.3:.3f});')
J(f'tl.fromTo("#choj", {{ scale: 1 }}, {{ scale: 1.22, svgOrigin: "540 930", duration: 4.3, ease: "power1.in" }}, {c0:.3f});')
J(f'tl.to("#chsu", {{ opacity: 1, duration: 0.3 }}, {c0 + 1.2:.3f});')
for i in range(4):
    J(f'tl.fromTo("#cf{i}", {{ scale: 0, opacity: 0, svgOrigin: "{(300 if i % 2 == 0 else 780)} 1180" }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2.5)" }}, {c0 + 1.6 + i*0.6:.3f});')
shake("#z2", c0 + 3.6, 21, 9)
# D
J(f'tl.fromTo("#db", {{ scale: 0, svgOrigin: "300 600" }}, {{ scale: 1, duration: 0.22, ease: "back.out(2.5)" }}, {CORTES[3] + 0.15:.3f});')
# E: la lluvia de mensajes sale de la boca de Paco y se estampa en el cliente
e0 = CORTES[4]
for i, (tx, x, y, r) in enumerate(lluvia):
    J(f'tl.fromTo("#el{i}", {{ x: {250 - x}, y: {1300 - y}, scale: 0.2, opacity: 0 }}, {{ x: 0, y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "power3.out" }}, {e0 + 0.12 + i*0.09:.3f});')
shake("#z4", e0 + 0.1, 25, 18)
J(f'tl.fromTo("#ec", {{ y: 0 }}, {{ y: 30, duration: 0.5, ease: "power2.out" }}, {e0 + 0.5:.3f});')
# F: boca de la jefa al hablar + pegatinas + CTA
for (t0, t1) in tiempos:
    t = t0
    while t < t1 - 0.05:
        J(f'tl.set("#fj_ba", {{ opacity: 1 }}, {t:.3f}); tl.set("#fj_bc", {{ opacity: 0 }}, {t:.3f}); tl.set("#fj_ba", {{ opacity: 0 }}, {t+0.09:.3f}); tl.set("#fj_bc", {{ opacity: 1 }}, {t+0.09:.3f});')
        t += 0.16
for i in range(4):
    J(f'tl.fromTo("#pg{i}", {{ scale: 0, rotation: {(-1)**i*20} }}, {{ scale: 1, rotation: {(-1)**i*-4}, duration: 0.28, ease: "back.out(3)" }}, {T_CTA + 0.4 + i*0.35:.3f});')
t_com = tiempos[1][0]
J(f'tl.fromTo("#ctabox", {{ y: 80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {t_com - 0.1:.3f});')
J(f'tl.to(".pegs", {{ opacity: 0, duration: 0.2 }}, {t_com - 0.1:.3f});')
J(f'tl.fromTo("#ctabox .coment", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.25, yoyo: true, repeat: 5 }}, {t_com + 0.4:.3f});')

# rótulo a mano fijo (como el original) y, en el remate, la frase de la jefa
caps = [f'<div id="rot0" class="rotulo clip" data-start="0" data-duration="{T_CTA:.3f}" data-track-index="9">cuando no has podido mirar<br>el móvil en toda la mañana</div>',
        f'<div id="rot1" class="rotulo clip" data-start="{T_CTA:.3f}" data-duration="{tiempos[1][0]-0.1-T_CTA:.3f}" data-track-index="9">«Tranquilo, Paco.<br>Ya los contesto yo.»</div>']

sfx = []
def fx(nombre, t, vol=0.6, dur=1.0):
    sfx.append(f'<audio id="fx{len(sfx)}" class="clip" src="assets/{nombre}" data-start="{max(0,t):.3f}" data-duration="{dur}" data-volume="{vol}" data-track-index="{12+len(sfx)}"></audio>')
fx("ring.wav", 0.0, 0.3, 1.6)
for i in range(len(avs)): fx("notification.mp3" if i % 2 == 0 else "ping.mp3", 1.72 + i*0.2, 0.3, 0.5)
fx("riser.mp3", c0 + 0.2, 0.35, 4.3)
for i in range(4): fx("pop.mp3", c0 + 1.6 + i*0.6, 0.35, 0.4)
fx("pop.mp3", CORTES[3] + 0.15, 0.4, 0.4)
fx("impact-bass-1.mp3", e0, 0.55, 1.0); fx("glitch-2.mp3", e0 + 0.05, 0.3, 0.8)
for i in range(len(lluvia)): fx("notification.mp3", e0 + 0.12 + i*0.09, 0.18, 0.4)
fx("whoosh.mp3", T_CTA - 0.05, 0.3, 0.5)
for i in range(4): fx("pop.mp3", T_CTA + 0.4 + i*0.35, 0.4, 0.4)
fx("sparkle.mp3", t_com, 0.45, 1.0)

html = f'''<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Bangers"; src: url("assets/fonts/bangers.woff2") format("woff2"); }}
      @font-face {{ font-family: "Comic Neue"; font-weight: 700; src: url("assets/fonts/comicneue700.woff2") format("woff2"); }}
      @font-face {{ font-family: "Gochi Hand"; src: url("assets/fonts/gochihand.woff2") format("woff2"); }}
      @font-face {{ font-family: "Inter"; font-weight: 900; src: url("assets/fonts/InterDisplay-Black.woff2") format("woff2"); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {CREMA}; }}
      #root {{ position: relative; width: 100%; height: 100%; background: {CREMA}; }}
      .esc {{ position: absolute; inset: 0; overflow: hidden; background: {CREMA}; }}
      svg.lienzo {{ position: absolute; inset: 0; width: 1080px; height: 1920px; }}
      .rotulo {{ position: absolute; top: 120px; left: 50px; right: 50px; z-index: 8; text-align: center; font-family: "Gochi Hand"; font-size: 84px; line-height: 1.02; color: {K}; }}
      .pegs {{ position: absolute; inset: 0; z-index: 6; }}
      .peg {{ position: absolute; background: #2e9e57; color: #fff; font-family: "Bangers"; font-size: 80px; letter-spacing: 2px; padding: 4px 30px; border: 7px solid {K}; border-radius: 18px; }}
      #pg0 {{ top: 440px; left: 60px; }} #pg1 {{ top: 600px; right: 50px; background: #128c4a; }} #pg2 {{ top: 1420px; left: 60px; background: #2c3e8f; }} #pg3 {{ top: 1580px; right: 70px; background: {NAR}; }}
      #ctabox {{ position: absolute; left: 0; right: 0; top: 430px; z-index: 7; display: flex; flex-direction: column; align-items: center; gap: 26px; }}
      #ctabox .marca {{ display: flex; align-items: center; gap: 16px; font-family: "Inter"; font-weight: 900; font-size: 70px; color: {K}; }}
      #ctabox .marca img {{ width: 90px; height: 90px; }}
      #ctabox .coment {{ background: {K}; color: #fff; font-family: "Bangers"; font-size: 104px; letter-spacing: 3px; padding: 6px 40px 10px; border-radius: 24px; }}
      #ctabox .coment em {{ font-style: normal; color: #ffd23f; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
      {chr(10).join(clips)}
      {chr(10).join(caps)}
      <audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-duration="{T}" data-volume="1" data-track-index="10"></audio>
      <audio id="musica" class="clip" src="assets/musica.mp3" data-start="0" data-duration="{T}" data-media-start="0" data-volume="0.09" data-fade-out="1" data-track-index="11"></audio>
      {chr(10).join(sfx)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>'''
open(f"{BASE}/p/index.html", "w").write(html)
print("T", T, "planos", len(P), "efectos", len(sfx), "voz", tiempos)
