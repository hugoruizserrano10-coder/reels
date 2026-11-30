"""Clon (30-nov) del viral de @nutshellanimations «Scam call 😳» (2,8 M vistas, 6,9x su mediana; anim. RedFlowerCrown):
suena el teléfono → «pone: scam likely» → «ignóralo» → «hoy no, listillo» → el estafador de manual (técnica, susto, «yo le
salvo») → le dicta el «número de cuenta» letra a letra → «léemelo» → «YOU_IDIOT» → «¡no vuelvas a llamar!».
Aquí: Paco (fontanero de la serie, ep. 4) está debajo del fregadero; la jefa (su recepcionista con IA, el móvil con gorra)
coge la llamada del comercial pesado de «Energías Superahorro» y le dicta S-O-Y-T-O-N-T-O. Giro: coge la siguiente llamada,
que es un cliente de verdad, y le da cita. Mismo estilo: dibujo a línea negra sobre blanco, rótulo rojo «ESPERA AL FINAL…»
con calavera arriba y la frase en mayúsculas pequeñas debajo; un plano por frase (~1,3 s), boca que se mueve con la voz.
Dibujo, guion y voces propios (Piper). Uso: python3 gen.py carpeta (con voz.json, y escribe carpeta/p/index.html)."""
import json, sys, re
BASE = sys.argv[1] if len(sys.argv) > 1 else "/tmp/com"
v = json.load(open(f"{BASE}/voz.json")); T = v["T"]; TR = v["trozos"]; W = v["words"]
K = "#141414"; NAR = "#f07a2a"; AZ = "#5b7fa6"; PIEL = "#f2c39b"
L = f'fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"'
F = f'fill="#fff" stroke="{K}" stroke-width="13" stroke-linejoin="round"'

def bocas(id_, abierta, cerrada):
    return f'<g id="{id_}_ba" opacity="0">{abierta}</g><g id="{id_}_bc">{cerrada}</g>'

# ---------------- la jefa: el móvil con gorra naranja ----------------
def jefa(id_, cara="normal", brazos="abajo"):
    ex, ey = (468, 950), (612, 950)
    def ojo(c, rx=38, ry=48, pr=15, dy=6):
        return f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{rx}" ry="{ry}" {F} stroke-width="10"/><circle cx="{c[0]+4}" cy="{c[1]+dy}" r="{pr}" fill="{K}"/>'
    cerrado = lambda c: f'<path d="M{c[0]-34} {c[1]+10} Q{c[0]} {c[1]-30} {c[0]+34} {c[1]+10}" {L} stroke-width="11"/>'
    if cara in ("normal", "contesta"):
        ojos = ojo(ex) + ojo(ey); cejas = f'<path d="M428 870 Q468 850 506 866 M574 866 Q612 850 652 870" {L} stroke-width="9"/>'
        ab = f'<path d="M490 1075 Q540 1150 590 1075 Z" fill="{K}"/>'; ce = f'<path d="M495 1085 Q540 1110 585 1085" {L} stroke-width="10"/>'
    elif cara == "picara":
        ojos = (f'<path d="M430 950 A38 40 0 0 0 506 950 Z" {F} stroke-width="10"/><circle cx="476" cy="968" r="13" fill="{K}"/>'
                f'<path d="M574 950 A38 40 0 0 0 650 950 Z" {F} stroke-width="10"/><circle cx="620" cy="968" r="13" fill="{K}"/>')
        cejas = f'<path d="M426 900 L508 925 M572 918 Q612 880 656 896" {L} stroke-width="10"/>'
        ab = f'<path d="M478 1070 Q560 1140 612 1050 Q560 1090 478 1070 Z" fill="{K}"/>'; ce = f'<path d="M478 1075 Q560 1115 612 1050" {L} stroke-width="11"/>'
    elif cara == "seria":
        ojos = (f'<path d="M430 945 A38 40 0 0 0 506 945 Z" {F} stroke-width="10"/><circle cx="470" cy="962" r="13" fill="{K}"/>'
                f'<path d="M574 945 A38 40 0 0 0 650 945 Z" {F} stroke-width="10"/><circle cx="614" cy="962" r="13" fill="{K}"/>')
        cejas = f'<path d="M426 905 L508 918 M572 918 L654 905" {L} stroke-width="10"/>'
        ab = f'<ellipse cx="540" cy="1090" rx="34" ry="16" fill="{K}"/>'; ce = f'<path d="M495 1092 L585 1092" {L} stroke-width="11"/>'
    elif cara == "susto":
        ojos = ojo(ex, 44, 58, 9, -4) + ojo(ey, 44, 58, 9, -4); cejas = f'<path d="M424 860 Q468 830 508 852 M572 852 Q612 830 656 860" {L} stroke-width="9"/>'
        ab = f'<ellipse cx="540" cy="1095" rx="36" ry="48" fill="{K}"/>'; ce = f'<ellipse cx="540" cy="1095" rx="26" ry="30" fill="{K}"/>'
    else:  # alivio / dicta / sonrie: ojos cerrados de felicidad
        ojos = cerrado(ex) + cerrado(ey); cejas = f'<path d="M430 885 Q468 866 506 880 M574 880 Q612 866 650 885" {L} stroke-width="9"/>'
        ab = f'<path d="M478 1060 Q540 1160 602 1060 Z" fill="{K}"/>'
        ce = f'<path d="M482 1066 Q540 1120 598 1066" {L} stroke-width="11"/>' if cara != "dicta" else f'<path d="M490 1066 Q540 1130 590 1066 Z" fill="{K}"/>'
    if brazos == "mejillas":
        br = (f'<path d="M330 1150 Q250 1110 300 1020" {L} stroke-width="14"/><circle cx="306" cy="1004" r="36" {F}/>'
              f'<path d="M750 1150 Q830 1110 780 1020" {L} stroke-width="14"/><circle cx="774" cy="1004" r="36" {F}/>')
    elif brazos == "manos":  # manos juntas (alivio)
        br = (f'<path d="M330 1180 Q300 1300 470 1330" {L} stroke-width="14"/><path d="M750 1180 Q780 1300 610 1330" {L} stroke-width="14"/>'
              f'<ellipse cx="540" cy="1330" rx="80" ry="44" {F}/>')
    elif brazos == "dedo":  # señala hacia arriba (dictando)
        br = (f'<path d="M330 1180 Q240 1250 230 1330" {L} stroke-width="14"/><circle cx="228" cy="1350" r="36" {F}/>'
              f'<path d="M750 1180 Q850 1100 840 980" {L} stroke-width="14"/><circle cx="840" cy="960" r="36" {F}/><path d="M846 930 L852 850" {L} stroke-width="16"/>')
    elif brazos == "jarra":
        br = (f'<path d="M330 1100 Q230 1180 300 1290 L335 1270" {L} stroke-width="14"/>'
              f'<path d="M750 1100 Q850 1180 780 1290 L745 1270" {L} stroke-width="14"/>')
    else:
        br = (f'<path d="M330 1180 Q240 1250 230 1330" {L} stroke-width="14"/><circle cx="228" cy="1350" r="36" {F}/>'
              f'<path d="M750 1180 Q840 1250 850 1330" {L} stroke-width="14"/><circle cx="852" cy="1350" r="36" {F}/>')
    return f'''<g id="{id_}">
      <path d="M470 1500 L460 1640 M610 1500 L620 1640" {L} stroke-width="14"/>
      <ellipse cx="440" cy="1650" rx="56" ry="24" fill="{K}"/><ellipse cx="640" cy="1650" rx="56" ry="24" fill="{K}"/>
      {br}
      <rect x="330" y="640" width="420" height="870" rx="74" {F} stroke-width="15"/>
      <rect x="368" y="720" width="344" height="700" rx="34" fill="#fff" stroke="{K}" stroke-width="7"/>
      <circle cx="540" cy="684" r="10" fill="{K}"/><rect x="490" y="1450" width="100" height="16" rx="8" fill="{K}"/>
      <path d="M352 680 Q360 520 540 512 Q720 520 728 680 Z" fill="{NAR}" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>
      <path d="M712 660 Q800 650 846 684 Q790 706 712 690 Z" fill="{NAR}" stroke="{K}" stroke-width="11" stroke-linejoin="round"/>
      <circle cx="540" cy="598" r="30" fill="#fff" stroke="{K}" stroke-width="7"/><circle cx="552" cy="590" r="24" fill="{NAR}"/>
      {cejas}{ojos}
      {bocas(id_, ab, ce)}
    </g>'''

# ---------------- el comercial pesado (cascos, bigote) ----------------
def comercial(id_, cara="normal", gris=False):
    piel = "#c8c8c8" if gris else "#fff"
    eL, eR = (462, 880), (618, 880)
    if cara == "normal":
        ojos = "".join(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="40" ry="34" fill="#fff" stroke="{K}" stroke-width="10"/><path d="M{c[0]-40} {c[1]-4} L{c[0]+40} {c[1]-4}" {L} stroke-width="12"/><circle cx="{c[0]+6}" cy="{c[1]+14}" r="12" fill="{K}"/>' for c in (eL, eR))
        cejas = f'<path d="M418 830 Q462 812 504 828 M576 828 Q618 812 662 830" {L} stroke-width="10"/>'
    elif cara == "ojos":
        ojos = "".join(f'<path d="M{c[0]-38} {c[1]} Q{c[0]} {c[1]+34} {c[0]+38} {c[1]}" {L} stroke-width="11"/>' for c in (eL, eR))
        cejas = f'<path d="M418 820 Q462 798 504 816 M576 816 Q618 798 662 820" {L} stroke-width="10"/>'
    elif cara == "heroe":
        ojos = "".join(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="34" ry="40" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{c[0]}" cy="{c[1]}" r="14" fill="{K}"/>' for c in (eL, eR))
        cejas = f'<path d="M418 820 L504 845 M576 845 L662 820" {L} stroke-width="13"/>'
    elif cara == "confuso":
        ojos = (f'<ellipse cx="{eL[0]}" cy="{eL[1]}" rx="48" ry="56" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{eL[0]}" cy="{eL[1]}" r="10" fill="{K}"/>'
                f'<ellipse cx="{eR[0]}" cy="{eR[1]+6}" rx="28" ry="26" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{eR[0]}" cy="{eR[1]+8}" r="9" fill="{K}"/>')
        cejas = f'<path d="M408 790 Q462 760 510 790 M580 850 L656 846" {L} stroke-width="10"/>'
    elif cara == "abajo":
        ojos = "".join(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="38" ry="34" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{c[0]+4}" cy="{c[1]+20}" r="12" fill="{K}"/>' for c in (eL, eR))
        cejas = f'<path d="M418 834 Q462 820 504 834 M576 834 Q618 820 662 834" {L} stroke-width="10"/>'
    else:  # enfado
        ojos = "".join(f'<ellipse cx="{c[0]}" cy="{c[1]+6}" rx="40" ry="38" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{c[0]+(10 if c==eL else -10)}" cy="{c[1]+10}" r="11" fill="{K}"/>' for c in (eL, eR))
        cejas = f'<path d="M410 812 L510 866 M570 866 L670 812" {L} stroke-width="15"/>'
    if cara == "enfado":
        ab = f'<rect x="490" y="1040" width="100" height="44" rx="10" fill="#fff" stroke="{K}" stroke-width="9"/><path d="M490 1062 L590 1062 M515 1040 L515 1084 M540 1040 L540 1084 M565 1040 L565 1084" {L} stroke-width="5"/>'
        ce = f'<path d="M495 1066 Q540 1046 585 1066" {L} stroke-width="11"/>'
    elif cara == "heroe":
        ab = f'<path d="M478 1040 Q540 1120 602 1040 Z" fill="{K}"/>'; ce = f'<path d="M482 1046 Q540 1090 598 1046" {L} stroke-width="11"/>'
    else:
        ab = f'<ellipse cx="540" cy="1058" rx="32" ry="24" fill="{K}"/>'; ce = f'<path d="M505 1058 Q540 1068 575 1058" {L} stroke-width="10"/>'
    brazos = ""
    if cara == "ojos":  # mano abierta explicando
        brazos = (f'<path d="M760 1400 Q860 1330 860 1220" {L} stroke-width="16"/><circle cx="866" cy="1196" r="46" fill="{piel}" stroke="{K}" stroke-width="11"/>'
                  f'<path d="M840 1160 L826 1110 M866 1152 L866 1098 M892 1160 L906 1112 M908 1196 L950 1180" {L} stroke-width="11"/>')
    elif cara == "heroe":  # puño en alto
        brazos = f'<path d="M780 1420 Q900 1250 930 1060" {L} stroke-width="16"/><circle cx="935" cy="1010" r="58" fill="{piel}" stroke="{K}" stroke-width="12"/><path d="M897 990 L973 990 M897 1020 L973 1020" {L} stroke-width="7"/>'
    elif cara == "enfado":  # manos arriba
        brazos = (f'<path d="M300 1420 Q200 1200 210 820" {L} stroke-width="16"/><circle cx="210" cy="790" r="50" fill="{piel}" stroke="{K}" stroke-width="11"/>'
                  f'<path d="M780 1420 Q880 1200 870 820" {L} stroke-width="16"/><circle cx="870" cy="790" r="50" fill="{piel}" stroke="{K}" stroke-width="11"/>')
    elif cara == "abajo":  # libreta y boli
        brazos = (f'<g transform="rotate(-12 600 1420)"><rect x="430" y="1310" width="340" height="250" rx="14" {F}/>'
                  f'<path d="M470 1300 L470 1330 M520 1300 L520 1330 M570 1300 L570 1330 M620 1300 L620 1330 M670 1300 L670 1330 M720 1300 L720 1330" {L} stroke-width="9"/>'
                  f'<text x="470" y="1430" font-family="Gochi Hand" font-size="64" fill="{K}">SOYTON…</text></g>'
                  f'<path d="M800 1560 L700 1420" stroke="{K}" stroke-width="18" stroke-linecap="round"/><circle cx="800" cy="1500" r="44" fill="{piel}" stroke="{K}" stroke-width="11"/>')
    preg = f'<text x="800" y="760" font-family="Bangers" font-size="220" fill="{K}">?</text>' if cara == "confuso" else ""
    return f'''<g id="{id_}">
      <path d="M180 1920 Q200 1330 540 1250 Q880 1330 900 1920 Z" fill="#fff" stroke="{K}" stroke-width="14"/>
      <path d="M470 1150 L470 1260 M610 1150 L610 1260" {L} stroke-width="13"/>
      <path d="M455 1262 L540 1330 L625 1262" {L} stroke-width="12"/><path d="M520 1330 L500 1560 L540 1610 L580 1560 L560 1330 Z" fill="{K}"/>
      {brazos}
      <circle cx="540" cy="900" r="250" fill="{piel}" stroke="{K}" stroke-width="14"/>
      <path d="M296 860 Q280 640 540 628 Q800 640 784 860 Q745 750 660 738 Q560 800 420 742 Q332 770 296 860 Z" fill="{K}"/>
      <path d="M282 900 Q285 595 540 590 Q795 595 798 900" fill="none" stroke="{K}" stroke-width="24"/>
      <rect x="244" y="820" width="78" height="160" rx="34" fill="{K}"/><rect x="758" y="820" width="78" height="160" rx="34" fill="{K}"/>
      <path d="M300 960 Q320 1090 440 1100" {L} stroke-width="12"/><ellipse cx="452" cy="1100" rx="24" ry="18" fill="{K}"/>
      {cejas}{ojos}
      <path d="M432 1010 Q470 952 540 985 Q610 952 648 1010 Q600 1032 540 1006 Q480 1032 432 1010 Z" fill="{K}"/>
      {bocas(id_, ab, ce)}
      {preg}
    </g>'''

# ---------------- Paco y la cocina ----------------
def cocina(id_, piernas=True, movil=True):
    p = ""
    if piernas:
        p = f'''<g id="{id_}pier"><path d="M430 1440 L380 1760 L470 1770 L505 1440 Z M560 1440 L600 1770 L690 1760 L640 1440 Z" fill="{AZ}" stroke="{K}" stroke-width="12" stroke-linejoin="round"/>
        <path d="M350 1760 Q350 1730 380 1730 L475 1730 Q495 1770 470 1800 L360 1800 Q340 1790 350 1760 Z M595 1730 L690 1730 Q720 1730 720 1760 Q730 1790 710 1800 L600 1800 Q575 1770 595 1730 Z" fill="{K}"/></g>'''
    m = ""
    if movil:
        m = f'<g id="{id_}mov"><g transform="translate(666 1095) scale(0.36)">{jefa(id_+"j", "susto")}</g></g>' \
            f'<g id="{id_}zz"><path d="M690 1400 L655 1370 L690 1340 L655 1310 M1000 1400 L1035 1370 L1000 1340 L1035 1310" {L} stroke-width="9"/></g>'
    return f'''<g id="{id_}">
      <path d="M0 1720 L1080 1720" {L} stroke-width="10"/>
      <path d="M100 760 L980 760 L980 820 L100 820 Z" {F}/>
      <path d="M380 760 Q380 640 470 640 Q560 640 560 700" {L} stroke-width="16"/><path d="M540 700 L580 700" {L} stroke-width="16"/>
      <rect x="140" y="820" width="800" height="640" {F}/>
      <rect x="250" y="870" width="580" height="560" fill="#e9e9e9" stroke="{K}" stroke-width="10"/>
      <path d="M470 870 L470 1040 Q470 1100 540 1100 L600 1100 L600 1180 M600 1180 L680 1180" {L} stroke-width="18"/>
      <path d="M140 820 L40 760 L40 1540 L140 1460 Z" {F}/><path d="M940 820 L1040 760 L1040 1540 L940 1460 Z" {F}/>
      <circle cx="110" cy="1140" r="12" fill="{K}"/><circle cx="970" cy="1140" r="12" fill="{K}"/>
      {p}{m}
    </g>'''

def paco_asoma(id_, cara="seria"):
    ojos = (f'<path d="M455 1180 A30 30 0 0 0 515 1180 Z" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="488" cy="1192" r="10" fill="{K}"/>'
            f'<path d="M560 1180 A30 30 0 0 0 620 1180 Z" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="592" cy="1192" r="10" fill="{K}"/>'
            f'<path d="M446 1140 L520 1160 M556 1160 L630 1140" {L} stroke-width="10"/>') if cara == "seria" else \
           (f'<ellipse cx="485" cy="1180" rx="32" ry="38" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="500" cy="1186" r="11" fill="{K}"/>'
            f'<ellipse cx="595" cy="1180" rx="22" ry="26" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="606" cy="1184" r="9" fill="{K}"/>'
            f'<path d="M446 1120 Q485 1100 520 1124 M565 1150 L630 1148" {L} stroke-width="10"/>')
    ab = f'<ellipse cx="540" cy="1310" rx="30" ry="22" fill="{K}"/>'; ce = f'<path d="M510 1312 L570 1312" {L} stroke-width="10"/>'
    return f'''<g id="{id_}">
      <path d="M0 1500 L1080 1500" {L} stroke-width="10"/>
      <rect x="-20" y="380" width="1120" height="1120" fill="#e9e9e9" stroke="{K}" stroke-width="12"/>
      <path d="M300 380 L300 620 Q300 700 400 700 L560 700" {L} stroke-width="22"/>
      <path d="M760 1500 Q760 1400 860 1380 L1080 1380" fill="{AZ}" stroke="{K}" stroke-width="12"/>
      <ellipse cx="540" cy="1230" rx="200" ry="190" fill="{PIEL}" stroke="{K}" stroke-width="13"/>
      <path d="M340 1170 Q345 1010 540 1004 Q735 1010 740 1170 Z" fill="#e8692e" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>
      <path d="M720 1150 Q820 1146 850 1180 Q800 1198 724 1188 Z" fill="#e8692e" stroke="{K}" stroke-width="11"/>
      {ojos}
      <path d="M440 1270 Q490 1236 540 1262 Q590 1236 640 1270 Q620 1300 540 1282 Q460 1300 440 1270 Z" fill="#6b4a33" stroke="{K}" stroke-width="8"/>
      {bocas(id_, ab, ce)}
      <path d="M230 1500 Q200 1440 250 1400" {L} stroke-width="14"/><circle cx="255" cy="1390" r="34" fill="{PIEL}" stroke="{K}" stroke-width="10"/>
      <path d="M250 1370 L190 1260 M175 1240 Q195 1225 210 1245 Q218 1262 198 1272" stroke="#8a8f96" stroke-width="18" stroke-linecap="round" fill="none"/>
    </g>'''

def libreta(id_):
    anillas = "".join(f'<path d="M{220+i*90} 520 Q{205+i*90} 470 {240+i*90} 460 Q{270+i*90} 470 {255+i*90} 560" {L} stroke-width="11"/>' for i in range(8))
    letras = "".join(f'<tspan id="{id_}l{i}">{c}</tspan>' for i, c in enumerate("SOYTONTO"))
    return f'''<g id="{id_}"><g transform="rotate(-7 540 1100)">
      <rect x="150" y="520" width="780" height="1100" rx="20" {F} stroke-width="15"/>{anillas}
      <path d="M150 700 L930 700" stroke="#9bb7e0" stroke-width="5"/><path d="M150 820 L930 820 M150 940 L930 940 M150 1060 L930 1060 M150 1180 L930 1180 M150 1300 L930 1300" stroke="#cfdcef" stroke-width="5"/>
      <text x="200" y="1050" font-family="Gochi Hand" font-size="196" fill="{K}" letter-spacing="2">{letras}</text>
      <path id="{id_}sub1" d="M200 1085 L500 1085" stroke="#e0262b" stroke-width="12" stroke-linecap="round" fill="none" stroke-dasharray="320" stroke-dashoffset="320"/>
      <path id="{id_}sub2" d="M520 1085 L900 1085" stroke="#e0262b" stroke-width="12" stroke-linecap="round" fill="none" stroke-dasharray="400" stroke-dashoffset="400"/>
      <path d="M840 1540 L1000 1300" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M845 1535 L830 1575 L860 1550 Z" fill="{K}"/>
    </g></g>'''

def aviso(id_, txt, y=380):  # notificación de llamada entrante
    return f'''<g id="{id_}"><rect x="140" y="{y}" width="800" height="150" rx="40" fill="{K}"/>
      <circle cx="230" cy="{y+75}" r="46" fill="#e0262b"/><path d="M205 {y+60} Q215 {y+100} 255 {y+95}" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/>
      <text x="300" y="{y+62}" font-family="Comic Neue" font-weight="700" font-size="36" fill="#bbb">Llamada entrante</text>
      <text x="300" y="{y+118}" font-family="Bangers" font-size="62" letter-spacing="2" fill="#fff">{txt}</text></g>'''

def calendario(id_):
    return f'''<g id="{id_}"><rect x="700" y="420" width="290" height="270" rx="26" {F}/><rect x="700" y="420" width="290" height="80" rx="26" fill="#e0262b" stroke="{K}" stroke-width="13"/>
      <text x="845" y="485" text-anchor="middle" font-family="Bangers" font-size="52" fill="#fff">MARTES</text>
      <text x="845" y="640" text-anchor="middle" font-family="Bangers" font-size="120" fill="{K}">10:00</text>
      <circle id="{id_}ok" cx="975" cy="680" r="56" fill="#2e9e57" stroke="{K}" stroke-width="10"/><path d="M945 680 L968 703 L1005 660" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round"/></g>'''

# ---------------- planos: uno por trozo de voz ----------------
def plano(pl, i):
    pid = f"p{i}"
    if pl == "suelo":      return cocina(pid) + f'<g id="{pid}b">{aviso(pid+"av", "COMERCIAL PESADO", 1040)}</g>', [pid + "j"]
    if pl == "pantalla":   return f'<g id="{pid}cam">{jefa(pid+"f", "susto", "mejillas")}</g>' + aviso(pid + "av", "COMERCIAL PESADO", 330), [pid + "f"]
    if pl == "fregadero":  return f'<g id="{pid}cam">{cocina(pid, movil=False)}</g>', []
    if pl == "picara":     return f'<g id="{pid}cam">{jefa(pid+"f", "picara", "jarra")}</g>', [pid + "f"]
    if pl == "picara2":    return f'<g id="{pid}cam" transform="translate(540 1000) scale(1.55) translate(-540 -1000)">{jefa(pid+"f", "picara", "jarra")}</g>', [pid + "f"]
    if pl == "contesta":   return f'<g id="{pid}cam">{jefa(pid+"f", "contesta", "abajo")}</g>', [pid + "f"]
    if pl == "seria":      return f'<g id="{pid}cam" transform="translate(540 1000) scale(1.4) translate(-540 -1000)">{jefa(pid+"f", "seria", "jarra")}</g>', [pid + "f"]
    if pl == "susto":      return f'<g id="{pid}cam">{jefa(pid+"f", "susto", "mejillas")}</g>', [pid + "f"]
    if pl == "alivio":     return f'<g id="{pid}cam">{jefa(pid+"f", "alivio", "manos")}</g>', [pid + "f"]
    if pl == "dicta":      return f'<g id="{pid}cam">{jefa(pid+"f", "dicta", "dedo")}</g>', [pid + "f"]
    if pl == "dicta2":     return f'<g id="{pid}cam" transform="translate(540 1000) scale(1.45) translate(-540 -1000)">{jefa(pid+"f", "dicta", "dedo")}</g>', [pid + "f"]
    if pl == "sonrie":     return f'<g id="{pid}cam">{jefa(pid+"f", "sonrie", "jarra")}</g>', [pid + "f"]
    if pl == "otra":       return f'<g id="{pid}cam">{jefa(pid+"f", "normal", "abajo")}</g>' + calendario(pid + "cal"), [pid + "f"]
    if pl == "com":        return f'<g id="{pid}cam">{comercial(pid+"f", "normal")}</g>', [pid + "f"]
    if pl == "com_ojos":   return f'<g id="{pid}cam">{comercial(pid+"f", "ojos")}</g>', [pid + "f"]
    if pl == "com_heroe":  return f'<g id="{pid}cam">{comercial(pid+"f", "heroe")}</g>', [pid + "f"]
    if pl == "com_confuso":return f'<g id="{pid}cam">{comercial(pid+"f", "confuso")}</g>', [pid + "f"]
    if pl == "com_escribe":return f'<g id="{pid}cam">{comercial(pid+"f", "abajo")}</g>', [pid + "f"]
    if pl == "com_enfado": return f'<g id="{pid}cam">{comercial(pid+"f", "enfado", gris=True)}</g>', [pid + "f"]
    if pl == "libreta":    return f'<g id="{pid}cam">{libreta(pid+"lb")}</g>', []
    if pl == "paco_asoma": return f'<g id="{pid}cam">{paco_asoma(pid+"f", "seria")}</g>', [pid + "f"]
    if pl == "paco_asoma2":return f'<g id="{pid}cam">{paco_asoma(pid+"f", "duda")}</g>', [pid + "f"]
    if pl == "cta":        return f'<g id="{pid}cam" transform="translate(540 1300) scale(0.78) translate(-540 -1100)">{jefa(pid+"f", "sonrie", "abajo")}</g>', [pid + "f"]
    raise ValueError(pl)

# agrupar trozos consecutivos del mismo plano «cta» en un solo clip
grupos = []
for tr in TR:
    if grupos and tr["plano"] == "cta" and grupos[-1][0]["plano"] == "cta": grupos[-1].append(tr)
    else: grupos.append([tr])
cortes = [0.0] + [g[0]["t0"] - 0.06 for g in grupos[1:]] + [T]
clips, js = [], []
J = js.append
bocas_de = {}
for gi, g in enumerate(grupos):
    a, b = cortes[gi], cortes[gi + 1]
    svg, quien = plano(g[0]["plano"], gi)
    extra = ""
    if g[0]["plano"] == "cta":
        extra = '''<div class="pegs"><div id="pg0" class="peg">LLAMADAS ✓</div><div id="pg1" class="peg">WHATSAPP ✓</div><div id="pg2" class="peg">CITAS ✓</div><div id="pg3" class="peg">24 H</div></div>
        <div id="ctabox"><div class="marca"><img src="assets/logo.svg"/>norte.local</div><div class="coment">COMENTA <em>RECEPCIÓN</em></div></div>'''
    clips.append(f'<div id="s{gi}" class="esc clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="0"><svg class="lienzo" viewBox="0 0 1080 1920" data-layout-allow-overflow><g id="z{gi}">{svg}</g></svg>{extra}</div>')
    # empujón suave de cámara en cada plano (como los zooms del original)
    J(f'tl.fromTo("#z{gi}", {{ scale: 1.0 }}, {{ scale: 1.045, svgOrigin: "540 1000", duration: {b-a:.2f}, ease: "none" }}, {a:.3f});')
    for tr in g:
        for q in quien: bocas_de.setdefault(q, []).extend([w for w in W if w["tr"] == tr["i"]])

# boca: abierta/cerrada siguiendo cada palabra
for q, ws in bocas_de.items():
    for w in ws:
        d = max(0.1, w["t1"] - w["t0"]); n = max(1, int(d / 0.16))
        for k in range(n):
            t = w["t0"] + k * d / n
            J(f'tl.set("#{q}_ba", {{ opacity: 1 }}, {t:.3f}); tl.set("#{q}_bc", {{ opacity: 0 }}, {t:.3f});')
            J(f'tl.set("#{q}_ba", {{ opacity: 0 }}, {t + d/n*0.6:.3f}); tl.set("#{q}_bc", {{ opacity: 1 }}, {t + d/n*0.6:.3f});')

def gi_de(plano_nombre, n=0):
    return [k for k, g in enumerate(grupos) if g[0]["plano"] == plano_nombre][n]
def tw(frag, tr=None, n=0):
    return [w for w in W if frag.lower() in w["w"].lower() and (tr is None or w["tr"] == tr)][n]["t0"]
def vibra(sel, t0, dur, a=7):
    J(f'tl.fromTo("{sel}", {{ rotation: -{a} }}, {{ rotation: {a}, transformOrigin: "50% 50%", duration: 0.05, yoyo: true, repeat: {max(1, int(dur/0.05)) | 1}, ease: "none" }}, {t0:.3f});')
def punch(sel, t, sc=1.1, o="540 1000"):
    J(f'tl.fromTo("{sel}", {{ scale: 1 }}, {{ scale: {sc}, svgOrigin: "{o}", duration: 0.18, ease: "back.out(2.5)" }}, {t:.3f});')
def shake(sel, t, n=6, a=14):
    J(f'tl.fromTo("{sel}", {{ x: 0 }}, {{ x: {a}, duration: 0.04, yoyo: true, repeat: {n}, ease: "none" }}, {t:.3f});')

# 0: el móvil vibra en el suelo desde el fotograma 0
g0 = 0; vibra("#p0mov", 0, cortes[1], 6)
J(f'tl.fromTo("#p0zz", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, yoyo: true, repeat: {int(cortes[1]/0.1) | 1} }}, 0);')
J('tl.fromTo("#p0b", { y: 260, opacity: 0 }, { y: 0, opacity: 1, duration: 0.25, ease: "back.out(2)" }, 0.05);')
k = gi_de("pantalla"); J(f'tl.fromTo("#p{k}av", {{ y: -300 }}, {{ y: 0, duration: 0.22, ease: "back.out(2)" }}, {cortes[k]:.3f});'); vibra(f"#p{k}cam", cortes[k], 0.6, 2)
k = gi_de("fregadero"); J(f'tl.fromTo("#p{k}pier", {{ y: 0 }}, {{ y: -14, duration: 0.18, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {cortes[k]:.3f});')
k = gi_de("picara2"); punch(f"#z{k}", cortes[k] + 0.05, 1.12)
k = gi_de("seria"); punch(f"#z{k}", tw("recepcionista", tr=7) - 0.05, 1.08)
for n in range(2):
    k = gi_de("susto", n); shake(f"#z{k}", cortes[k] + 0.05, 5, 10)
k = gi_de("com_heroe"); J(f'tl.fromTo("#z{k}", {{ rotation: -3 }}, {{ rotation: 3, svgOrigin: "540 1000", duration: 0.12, yoyo: true, repeat: 3 }}, {tw("Digo") :.3f});')
k = gi_de("com_confuso"); punch(f"#z{k}", cortes[k] + 0.05, 1.1)
# la libreta: aparece SOYTONTO, se subraya «SOY» y luego «TONTO»
k = gi_de("libreta"); t_soy = tw("Soy…"); t_tonto = tw("tonto.")
J(f'tl.fromTo("#p{k}lbsub1", {{ strokeDashoffset: 320 }}, {{ strokeDashoffset: 0, duration: 0.25 }}, {t_soy:.3f});')
J(f'tl.fromTo("#p{k}lbsub2", {{ strokeDashoffset: 400 }}, {{ strokeDashoffset: 0, duration: 0.25 }}, {t_tonto:.3f});')
J(f'tl.fromTo("#z{k}", {{ scale: 1.25 }}, {{ scale: 1.0, svgOrigin: "540 1000", duration: 0.5, ease: "power3.out" }}, {cortes[k]:.3f});')
k = gi_de("com_enfado"); shake(f"#z{k}", cortes[k] + 0.05, 9, 16)
k = gi_de("otra"); J(f'tl.fromTo("#p{k}cal", {{ scale: 0, svgOrigin: "845 555" }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {tw("Martes"):.3f});')
k = gi_de("cta")
for i, f in enumerate(("llamadas", "WhatsApp", "citas", "Veinticuatro")):
    J(f'tl.fromTo("#pg{i}", {{ scale: 0, rotation: {(-1)**i*20} }}, {{ scale: 1, rotation: {(-1)**i*-4}, duration: 0.28, ease: "back.out(3)" }}, {tw(f) - 0.05:.3f});')
t_com = tw("Comenta")
J(f'tl.fromTo("#ctabox", {{ y: 80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {t_com - 0.1:.3f});')
J(f'tl.to(".pegs", {{ opacity: 0, duration: 0.2 }}, {t_com - 0.1:.3f});')
J(f'tl.fromTo("#ctabox .coment", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.25, yoyo: true, repeat: 5 }}, {t_com + 0.4:.3f});')

# ---------------- rótulo de arriba + frase (como el original: rojo y debajo la frase en mayúsculas) ----------------
pages = []
for tr in TR:
    ws = [w for w in W if w["tr"] == tr["i"]]; cur = []
    for i, w in enumerate(ws):
        cur.append(w)
        largo = len(" ".join(x["w"] for x in cur)); sig = len(ws[i + 1]["w"]) + 1 if i + 1 < len(ws) else 0
        if largo + sig > 40 or (w["w"][-1] in ".?!:" and largo > 14 and i < len(ws) - 2) or i == len(ws) - 1:
            pages.append(cur); cur = []
caps = []
for k, p in enumerate(pages):
    t0 = max(0, p[0]["t0"] - 0.08); t1 = pages[k + 1][0]["t0"] - 0.08 if k + 1 < len(pages) else T
    txt = " ".join(w["w"] for w in p).upper()
    caps.append(f'<div class="frase clip" data-start="{t0:.3f}" data-duration="{t1-t0:.3f}" data-track-index="9">{txt}</div>')

sfx = []
def fx(nombre, t, vol=0.6, dur=1.0):
    sfx.append(f'<audio class="clip" src="assets/{nombre}" data-start="{max(0,t):.3f}" data-duration="{dur}" data-volume="{vol}" data-track-index="{12+len(sfx)}"></audio>')
fx("ring.wav", 0.0, 0.35, 2.6)
fx("pop.mp3", cortes[gi_de("picara2")], 0.35, 0.4)
fx("whoosh.mp3", cortes[gi_de("com")] - 0.05, 0.3, 0.5)
fx("impact-bass-2.mp3", cortes[gi_de("susto")], 0.4, 0.8)
fx("glitch-1.mp3", tw("Digo"), 0.3, 0.5)
for t in [tw("Ese."), tw("O.", tr=19), tw("griega."), ] + [w["t0"] for w in W if w["tr"] == 23]: fx("click.mp3", t, 0.45, 0.3)
fx("impact-bass-1.mp3", t_soy, 0.55, 0.9); fx("impact-bass-2.mp3", t_tonto, 0.7, 1.0)
fx("boing.wav", cortes[gi_de("com_enfado")] + 0.05, 0.4, 0.6)
fx("ring.wav", cortes[gi_de("otra")] - 0.55, 0.3, 0.7); fx("chime.mp3", tw("Martes"), 0.4, 0.9)
for f in ("llamadas", "WhatsApp", "citas", "Veinticuatro"): fx("pop.mp3", tw(f), 0.45, 0.4)
fx("sparkle.mp3", t_com, 0.45, 1.0)

calavera = f'<svg class="cal" viewBox="0 0 100 100"><path d="M50 8 C24 8 10 26 12 48 C13 60 20 66 24 70 L26 84 L74 84 L76 70 C80 66 87 60 88 48 C90 26 76 8 50 8 Z" fill="#f4f4f4" stroke="{K}" stroke-width="5"/><ellipse cx="35" cy="48" rx="10" ry="12" fill="{K}"/><ellipse cx="65" cy="48" rx="10" ry="12" fill="{K}"/><path d="M50 58 L45 68 L55 68 Z" fill="{K}"/><path d="M38 84 L38 74 M50 84 L50 74 M62 84 L62 74" stroke="{K}" stroke-width="4"/></svg>'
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
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #fff; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #fff; }}
      .esc {{ position: absolute; inset: 0; overflow: hidden; background: #fff; }}
      svg.lienzo {{ position: absolute; inset: 0; width: 1080px; height: 1920px; }}
      #banda {{ position: absolute; top: 0; left: 0; right: 0; height: 350px; background: #fff; z-index: 7; }}
      #cabecera {{ position: absolute; top: 96px; left: 0; right: 0; z-index: 8; display: flex; justify-content: center; align-items: center; gap: 14px; font-family: "Bangers"; font-size: 104px; letter-spacing: 3px; color: #e0262b; }}
      #cabecera .cal {{ width: 92px; height: 92px; }}
      .frase {{ position: absolute; top: 218px; left: 60px; right: 60px; z-index: 8; text-align: center; font-family: "Comic Neue"; font-weight: 700; font-size: 54px; line-height: 1.12; color: {K}; letter-spacing: 1px; }}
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
      <div id="banda"></div><div id="cabecera">ESPERA AL FINAL… {calavera}</div>
      {chr(10).join(caps)}
      <audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-duration="{T}" data-volume="1" data-track-index="10"></audio>
      <audio id="musica" class="clip" src="assets/musica.mp3" data-start="0" data-duration="{T}" data-media-start="0" data-volume="0.07" data-fade-out="1" data-track-index="11"></audio>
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
print("planos", len(grupos), "frases", len(pages), "efectos", len(sfx), "T", T, "cortes/10s", round(10 * (len(grupos) - 1) / T, 1))
